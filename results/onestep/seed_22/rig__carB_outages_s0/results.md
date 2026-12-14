# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.31 |            15.1  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |      70.6  |            10.1  |           215 |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Detector R (no tuning)                |      67.4  |             9.43 |           205 |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |      88.7  |             9.82 |           271 |                3.79 |           6.79 |          2.07  |          0 |              nan |             nan    |
| Library (llm)                         |      37.5  |             8.61 |           113 |                2.49 |           6.19 |          0.286 |          5 |              nan |             nan    |
| Library, true condition (llm)         |      45.3  |             8.32 |           137 |                2.52 |           5.85 |          0.287 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      38.8  |            12.1  |           117 |                2.48 |           6.07 |          0.532 |          4 |              nan |             nan    |
| Library + online update (llm)         |      36.3  |             8.43 |           109 |                2.48 |           6.24 |          0.228 |        nan |                2 |               5.5  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.39 |                              7.29 |                 7.14 |
