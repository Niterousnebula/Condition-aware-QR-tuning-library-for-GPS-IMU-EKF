# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       57.8 |             8.46 |           170 |                2.9  |           5.04 |           1.31 |          0 |              nan |             nan    |
| Library (gwo)                         |       74.7 |             9.22 |           219 |                2.9  |           9.63 |           1.59 |          8 |              nan |             nan    |
| Library, true condition (gwo)         |       51.6 |             7.94 |           150 |                2.97 |           9.49 |           1.47 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       63.5 |             8.57 |           186 |                2.93 |           9.59 |           1.69 |          6 |              nan |             nan    |
| Static (bo)                           |       57.2 |            11.6  |           167 |                2.85 |           8.49 |          57.3  |          0 |              nan |             nan    |
| Library (bo)                          |      125   |             8.95 |           369 |                2.97 |           9.83 |           1.27 |          8 |              nan |             nan    |
| Library, true condition (bo)          |       84.3 |             7.87 |           247 |                2.93 |           9.62 |           1.24 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      131   |             8.94 |           386 |                2.93 |           9.74 |           2.21 |          6 |              nan |             nan    |
| Library + online update (gwo)         |       70.3 |             9.54 |           206 |                2.94 |           9.56 |           1.46 |        nan |                1 |               7.33 |
| Library + online update (bo)          |      131   |             9.14 |           385 |                3.02 |           9.66 |           1.15 |        nan |                1 |               7.76 |
| Raw GPS                               |        5.8 |            10.4  |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |           403 |                5.13 |           7.2  |           3.07 |          0 |              nan |               9.61 |
| Detector R (no tuning)                |      158   |             9.37 |           464 |                4.96 |           7.48 |           2.77 |         39 |              nan |             nan    |
| Static (llm)                          |      103   |            18    |           292 |               56.8  |          27.7  |          14.6  |          0 |              nan |             nan    |
| Library (llm)                         |       43.4 |            11.1  |           125 |                2.93 |           9    |           8.95 |          8 |              nan |             nan    |
| Library, true condition (llm)         |       59.4 |             8.83 |           173 |                2.98 |           8.6  |           8.8  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       65   |             8.84 |           190 |                3.01 |           8.07 |          13.4  |          6 |              nan |             nan    |
| Library + online update (llm)         |       45.4 |            11.6  |           131 |                2.94 |           9.32 |           8.93 |        nan |                1 |               7.78 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.61 |                              8.09 |                 10.1 |
