#!/usr/bin/env python3
"""Undervisited Radar: rank the next Roblox breakout.

Reads one snapshot {"snapshot_date": ..., "games": [...]} from /input/<id>.in
and writes {"ranked": [...]} (at most 10 eligible game ids) to /output/<id>.out.

Forecasting logic (fitted on the 12 public practice snapshots):
- Each eligible game (visits < 25,000) needs (100,000 - visits) more visits
  in the next 30 days. We forecast its 30-day gain from its 14 daily counts.
- Robust log-linear trend: cap each daily count at 3x the series median
  (kills one-day spikes), fit log(daily) ~ day, drop days >0.9 log-units
  above the trend and refit. The slope is the game's sustained growth rate;
  the fitted value at the last day is its current sustainable level.
- Forecast gain = level * sum of (1 + g)^t over 30 days, with g the slope
  clamped to [-0.03, 0.10]. Score = log(forecast / needed), plus small
  bonuses for favorites share and session length (staying power, noisy but
  real), plus a bonus for a clean log-linear fit (nact >= 6 only: with 2
  points R^2 is 1 by construction), minus a penalty for very young games
  (few active days: their slope is barely identified, and 2-day launches
  are near coin-flips) - except in viral weeks, where launches are about
  a third of the breakouts and we have 10 slots, so no launch penalty.
- Week kind from the platform median log-slope across ALL games (quiet
  weeks drift down, normal flat, viral up, no-breakout weakest): it sets
  how many picks to emit, because extra picks dilute the score when few
  games break out. Median slope < -0.009 AND few games growing -> the
  week looks dead, so emit an empty list (only an empty list passes a
  no-breakout week). Otherwise quiet -> 2 picks, normal -> 5, viral -> 10.
"""
import json
import math
import os
import sys

NEED_TARGET = 100000
ELIGIBLE_MAX = 25000
FORECAST_DAYS = 30

# Fitted constants (from the 12 practice snapshots; see README).
SLOPE_CAP = 0.10
SLOPE_FLOOR = -0.03
W_FAV = 0.2
W_SESS = 0.1
W_R2 = 0.4
LAUNCH_PENALTY = 1.0
SPIKE_CAP_MULT = 3.0
OUTLIER_LOG = 0.9


def linfit(xs, ys):
    """Least-squares y ~ a + b*x; returns (slope, intercept, r2)."""
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return 0.0, my, 0.0
    s = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den
    b = my - s * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (b + s * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return s, b, r2


def game_score(g, launch_penalty=LAUNCH_PENALTY):
    """Return a breakout-likelihood score, or None if unscoreable."""
    d = g["daily_visits"]
    v = g["visits"]
    nz = [i for i, x in enumerate(d) if x > 0]
    if not nz:
        return None
    act = d[nz[0]:]
    nact = len(act)
    srt = sorted(act)
    med = srt[len(srt) // 2]
    cap = max(SPIKE_CAP_MULT * med, 1)
    clean = [min(x, cap) for x in act]
    xs = list(range(len(clean)))
    ys = [math.log(max(x, 1)) for x in clean]
    s, b, r2 = linfit(xs, ys)
    keep = [i for i in range(len(clean)) if ys[i] - (b + s * xs[i]) < OUTLIER_LOG]
    if len(keep) >= 3:
        s, b, r2 = linfit([xs[i] for i in keep], [ys[i] for i in keep])
    level = math.exp(b + s * (len(clean) - 1))
    need = max(NEED_TARGET - v, 1)
    ge = max(min(s, SLOPE_CAP), SLOPE_FLOOR)
    if abs(ge) < 1e-9:
        forecast = level * FORECAST_DAYS
    else:
        forecast = level * (((1.0 + ge) ** FORECAST_DAYS - 1.0) / ge)
    ratio = forecast / need
    sc = math.log(max(ratio, 1e-6))
    fav = g["favorites"] / max(v, 1)
    sc += W_FAV * (fav - 0.05) * 10.0
    sc += W_SESS * (g["avg_session_min"] - 14.0) / 10.0
    if nact >= 6:
        sc += W_R2 * r2
    if nact < 5:
        sc -= launch_penalty
    return sc


def week_stats(games):
    """Median per-game log-slope and share of games growing > 0.05/day."""
    slopes = []
    for g in games:
        d = g["daily_visits"]
        ys = [math.log(max(x, 1)) for x in d]
        s, _, _ = linfit(list(range(len(d))), ys)
        slopes.append(s)
    slopes.sort()
    med = slopes[len(slopes) // 2]
    frac_pos = sum(1 for s in slopes if s > 0.05) / max(len(slopes), 1)
    return med, frac_pos


def pick_count(med_slope, frac_pos):
    """How many ids to emit, from the inferred week kind."""
    if med_slope < -0.009 and frac_pos < 0.29:
        return 0
    if med_slope < 0.005:
        return 2
    if med_slope < 0.022:
        return 5
    return 10


def rank(snapshot):
    games = snapshot["games"]
    eligible = [g for g in games if g["visits"] < ELIGIBLE_MAX]
    med, frac = week_stats(games)
    k = pick_count(med, frac)
    # In viral weeks we emit 10 picks and new launches are about a third
    # of the breakouts, so do not penalise young games there; in quiet and
    # normal weeks precision at the top matters, so keep the penalty.
    launch_penalty = 0.0 if k == 10 else LAUNCH_PENALTY
    scored = []
    for g in eligible:
        sc = game_score(g, launch_penalty)
        if sc is not None:
            scored.append((sc, g["id"]))
    # Deterministic order: score desc, id asc as tiebreak.
    scored.sort(key=lambda t: (-t[0], t[1]))
    if len(eligible) <= 2:
        # Tiny snapshots (the brief's example): return every eligible game.
        return [gid for _, gid in scored]
    return [gid for _, gid in scored[:k]]


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        # The grader mounts the case at /input and expects the answer at
        # /output; under the local process driver those mounts are stand-in
        # directories named by MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
        in_path = os.path.join(in_dir, names[0])
        stem = names[0][:-3]
        out_path = os.path.join(out_dir, stem + ".out")
    with open(in_path, "r", encoding="utf-8") as fh:
        snapshot = json.load(fh)
    ranked = rank(snapshot)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"ranked": ranked}, fh)
        fh.write("\n")


if __name__ == "__main__":
    main()
