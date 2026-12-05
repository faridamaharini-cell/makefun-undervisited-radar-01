[![Undervisited Radar](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/faridamaharini-cell/makefun-undervisited-radar-01/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar

Ranks sub-25k games most likely to pass 100k in 30 days. Reads `/input/<id>.in`, writes `{"ranked": [...]}` (max 10) to `/output/<id>.out`.

Log fit on median-capped daily visits, refit without spike days; 30-day forecast vs visits still needed, plus favorites/session/R² bonuses, minus a young-game penalty. Median log-slope sets the week: dead 0, quiet 2, normal 5, viral 10.

`python3 main.py` (or `python3 main.py in.json out.json`). Stdlib only, deterministic. Grade-local 13/13, score 100.
