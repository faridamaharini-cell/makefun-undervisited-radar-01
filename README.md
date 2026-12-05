[![Undervisited Radar](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar

Ranks sub-25k games by odds of hitting 100k in 30 days. Takes `/input/<id>.in`, writes `{"ranked": [...]}` (max 10) to `/output/<id>.out`.

Log fit on median-capped visits, refit without spike days; 30-day forecast vs the gap to 100k. Favorites, session length, R² lift the score; short histories lose a point. Median log-slope sets size: dead 0, quiet 2, steady 5, viral 10.

Run `python3 main.py` (or `python3 main.py in.json out.json`). Stdlib only — 13/13, score 100.
