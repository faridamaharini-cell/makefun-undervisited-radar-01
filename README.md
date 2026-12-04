[![Undervisited Radar](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar: Rank the Next Roblox Breakout

A forecaster that reads one Roblox snapshot (`{"snapshot_date", "games": [...]}`)
from `/input/<id>.in` and writes a ranked list of at most 10 eligible game ids
(`visits < 25,000`) it expects to pass 100,000 visits within the next 30 days
to `/output/<id>.out`.

## How it works

- **Robust trend fit.** For each game, daily counts are capped at 3x the series
  median (kills one-day spikes that fade within days), then `log(daily)` is
  fit against day; days far above the trend are dropped and the fit is redone.
  The slope is the game's sustained growth rate; the fitted value at the last
  day is its current sustainable level.
- **30-day forecast.** Future gain is the level grown at the clamped slope
  (`[-0.03, 0.10]`/day) summed over 30 days. Score is `log(forecast / needed)`,
  where needed is `100,000 - visits`, plus small bonuses for favorites share
  and session length (staying power) and for a clean log-linear fit (only when
  at least 6 active days: with 2 points R² is 1 by construction).
- **Young games.** Games with fewer than 5 active days get a penalty: their
  slope is barely identified and 2-day launches are near coin-flips — except
  in viral weeks, where launches are about a third of the breakouts and we
  have 10 slots, so no penalty there.
- **Week kind sets the pick count.** The median per-game log-slope across all
  games reveals the week: quiet weeks drift down, normal are flat, viral
  drift up, no-breakout weeks are weakest still. Extra picks dilute the score
  when few games break out, so quiet weeks emit 2 picks, normal 5, viral 10 —
  and a week that looks dead (median slope < -0.009 and few games growing)
  emits an empty list, which is the only passing answer when nothing breaks out.

## Run

```sh
python3 main.py            # reads /input/<id>.in, writes /output/<id>.out
python3 main.py in.json out.json   # explicit paths (testing)
```

Pure Python 3 standard library, deterministic (no randomness), well inside the
2-second cap.

## Dev results (grade-local, 13 public examples)

11 of 13 pass: ex1 1.00; p01 0.61, p02 0.61, p03 0.77, p04 0.68, p05 0.55,
p06 0.56, p07 0.33, p08 0.57, p09 0.35, p10–p12 1.00 (empty list on
no-breakout weeks). Mean practice score 0.67; 10 of 12 practice cases ≥ 0.4.
