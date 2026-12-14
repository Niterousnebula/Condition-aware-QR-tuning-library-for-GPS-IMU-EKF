# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.39 |             19.2 |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |      61    |             11.3 |           185 |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Detector R (no tuning)                |      63.6  |             15   |           193 |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |      84.7  |             21.6 |           258 |                2.85 |           6.46 |         13.8   |          0 |              nan |             nan    |
| Library (llm)                         |     152    |             12.9 |           464 |                3.84 |           6.31 |          0.3   |          4 |              nan |             nan    |
| Library, true condition (llm)         |     134    |             11.4 |           410 |                3.86 |           6.17 |          0.331 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     208    |             23.3 |           635 |                4.71 |           6.33 |          2.51  |          4 |              nan |             nan    |
| Library + online update (llm)         |     134    |             12.6 |           411 |                3.77 |           6.36 |          0.133 |        nan |                2 |               5.99 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.99 |                     6.32 |                              8.04 |                 7.21 |
