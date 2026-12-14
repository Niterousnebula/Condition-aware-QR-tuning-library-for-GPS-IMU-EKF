# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        5.8 |            10.4  |         nan   |                3.93 |           4.2  |         nan    |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |         403   |                5.13 |           7.2  |           3.07 |          0 |              nan |               9.61 |
| Detector R (no tuning)                |      158   |             9.37 |         464   |                4.96 |           7.48 |           2.77 |         39 |              nan |             nan    |
| Static (llm)                          |       79   |            18    |          78.9 |              146    |          70.8  |          44.9  |          0 |              nan |             nan    |
| Library (llm)                         |       71   |            12.3  |         208   |                3    |           9.61 |          24.8  |          8 |              nan |             nan    |
| Library, true condition (llm)         |       93.6 |            12.2  |         275   |                2.94 |           9.41 |          23.8  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       63   |             9.95 |         184   |                2.99 |           7.59 |          41.7  |          6 |              nan |             nan    |
| Library + online update (llm)         |       71.2 |            12.7  |         208   |                3    |           9.92 |          24.8  |        nan |                1 |               6.96 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.61 |                              8.09 |                 10.1 |
