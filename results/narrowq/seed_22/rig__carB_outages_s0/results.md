# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.31 |            15.1  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |      70.6  |            10.1  |           215 |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Detector R (no tuning)                |      67.4  |             9.43 |           205 |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |      84.5  |             7.82 |           257 |                6.97 |           8.97 |          7.21  |          0 |              nan |             nan    |
| Library (llm)                         |      88.9  |             8    |           271 |                7.4  |           8.59 |          4.4   |          5 |              nan |             nan    |
| Library, true condition (llm)         |     101    |             8.22 |           309 |                7.34 |           9.11 |          5.08  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      85.4  |             8.22 |           260 |                7.4  |           8.48 |          4.94  |          4 |              nan |             nan    |
| Library + online update (llm)         |      88.2  |             7.69 |           269 |                7.4  |           8.62 |          4.2   |        nan |                2 |               9.94 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.39 |                              7.29 |                 7.14 |
