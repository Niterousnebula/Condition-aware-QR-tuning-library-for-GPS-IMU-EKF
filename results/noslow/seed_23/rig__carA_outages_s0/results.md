# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        5.8 |            10.4  |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |           403 |                5.13 |           7.2  |           3.07 |          0 |              nan |               9.61 |
| Detector R (no tuning)                |      158   |             9.37 |           464 |                4.96 |           7.48 |           2.77 |         39 |              nan |             nan    |
| Static (llm)                          |       45.4 |            17.5  |           123 |                7.66 |          21.1  |          28.2  |          0 |              nan |             nan    |
| Library (llm)                         |       46   |            11.2  |           133 |                2.9  |           9.23 |          10.5  |          8 |              nan |             nan    |
| Library, true condition (llm)         |       53.9 |             8.94 |           157 |                3    |           8.85 |          10.5  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       81.1 |             9.04 |           238 |                3.02 |           7.96 |          17.5  |          6 |              nan |             nan    |
| Library + online update (llm)         |       43.3 |            11.7  |           125 |                2.91 |           9.57 |          10.5  |        nan |                1 |               7.89 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.61 |                              8.09 |                 10.1 |
