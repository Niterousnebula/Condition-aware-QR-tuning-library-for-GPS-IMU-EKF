# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       67.4 |             11.7 |         198   |                3.12 |           4.8  |           1.34 |          0 |              nan |             nan    |
| Library (gwo)                         |       36.5 |             13   |         105   |                2.97 |           6.46 |           1.3  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       68.9 |             12.5 |         202   |                3.03 |           6.06 |           1.28 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       47.2 |             12.4 |         138   |                2.98 |           6.36 |           2.08 |          4 |              nan |             nan    |
| Static (bo)                           |       46.9 |             10.8 |         137   |                2.93 |           5.18 |          14.8  |          0 |              nan |             nan    |
| Library (bo)                          |       32.2 |             12.4 |          92.5 |                2.92 |           6.47 |           1.93 |          4 |              nan |             nan    |
| Library, true condition (bo)          |       82.2 |             12   |         241   |                3.01 |           6.12 |           1.81 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       36   |             12.3 |         104   |                2.96 |           6.43 |          15.3  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       54.8 |             16.3 |         159   |                2.97 |           9.54 |           1.35 |        nan |                2 |               6.9  |
| Library + online update (bo)          |       96.9 |             17.7 |         284   |                2.95 |          11.4  |           4.28 |        nan |                2 |               7.35 |
| Raw GPS                               |      131   |             12.8 |         385   |                3.93 |           4.2  |         nan    |        nan |              nan |               7.36 |
| Baseline THETA0                       |      152   |             11.1 |         447   |                5.02 |           7.29 |           3.35 |          0 |              nan |               9.05 |
| Sage-Husa (adaptive R)                |      183   |             19.5 |         529   |               69.6  |          30.8  |           0.34 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      154   |             13.8 |         454   |                4.98 |           8.59 |           2.7  |         40 |              nan |             nan    |
| Static (llm)                          |      141   |             14.1 |         413   |                3.38 |           8.78 |           2.67 |          0 |              nan |             nan    |
| Library (llm)                         |      104   |             16   |         304   |                2.8  |          10.1  |          27.2  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       70.7 |             16.5 |         206   |                2.84 |           9.99 |          20.8  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      106   |             15.9 |         310   |                2.79 |           9.97 |          31.4  |          4 |              nan |             nan    |
| Library + online update (llm)         |      102   |             19.7 |         300   |                2.79 |          11    |          27.3  |        nan |                2 |               8.55 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.81 |                     9.05 |                              7.58 |                 10.1 |
