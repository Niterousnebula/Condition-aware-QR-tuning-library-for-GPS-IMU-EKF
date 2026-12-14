# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.31 |            15.1  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |      70.6  |            10.1  |           215 |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Detector R (no tuning)                |      67.4  |             9.43 |           205 |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |      57    |             8.35 |           172 |                7.88 |          10.4  |          7.73  |          0 |              nan |             nan    |
| Library (llm)                         |      77.3  |            12.1  |           235 |                3.09 |           8.55 |         11.3   |          5 |              nan |             nan    |
| Library, true condition (llm)         |      67.5  |             7.96 |           205 |                3.11 |           9.16 |         12.2   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      54.4  |             9.12 |           165 |                3.09 |           6.59 |         52.2   |          4 |              nan |             nan    |
| Library + online update (llm)         |      83.2  |            13.9  |           253 |                3.07 |           8.63 |         10.5   |        nan |                2 |              12.8  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.39 |                              7.29 |                 7.14 |
