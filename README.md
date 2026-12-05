[![Undervisited Radar](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar

Ranks games under 25,000 visits most likely to pass 100,000 in 30 days. Reads a snapshot from `/input/<id>.in`, writes `{"ranked": [...]}` (max 10 ids) to `/output/<id>.out`.

Method: cap daily counts at 3x the median, fit log(daily) vs day, drop outlier days and refit; forecast 30-day gain at the clamped slope, score log(forecast/needed) plus small bonuses for favorites share, session length and clean fits, minus a penalty for very young games (not in viral weeks). The median log-slope across all games sets the week kind and pick count: dead 0, quiet 2, normal 5, viral 10.

Run: `python3 main.py` (or `python3 main.py in.json out.json`). Pure stdlib, deterministic. Grade-local 13/13, score 100.
