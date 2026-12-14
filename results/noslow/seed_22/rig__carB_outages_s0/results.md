# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.31 |            15.1  |         nan   |                2.56 |           5.74 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |      70.6  |            10.1  |         215   |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Detector R (no tuning)                |      67.4  |             9.43 |         205   |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |      72.2  |             8.57 |         219   |                8.53 |          10.8  |          8.06  |          0 |              nan |             nan    |
| Library (llm)                         |      15.2  |             9.83 |          39.5 |                3.35 |           8.82 |         13.1   |          5 |              nan |             nan    |
| Library, true condition (llm)         |      25.1  |             8.08 |          72.4 |                3.38 |           9.53 |         14.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      61.4  |            11.8  |         187   |                3.4  |           6.63 |         60.9   |          4 |              nan |             nan    |
| Library + online update (llm)         |      15.2  |             9.18 |          39.5 |                3.35 |           8.86 |         13     |        nan |                2 |              12.6  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.39 |                              7.29 |                 7.14 |
