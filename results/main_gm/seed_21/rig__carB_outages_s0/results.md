# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       30.7 |             25.9 |     88        |                4.54 |           7.62 |         18.7   |          0 |              nan |             nan    |
| Library (gwo)                         |       37.2 |             24.2 |    110        |                4.14 |           7.23 |          0.82  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       47.2 |             24.7 |    141        |                4.11 |           7.45 |          0.854 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       34.5 |             25.4 |    101        |                4.12 |           7.06 |          1.15  |          2 |              nan |             nan    |
| Static (bo)                           |       70.5 |             25.9 |    213        |                4.33 |           6.17 |          9.61  |          0 |              nan |             nan    |
| Library (bo)                          |      108   |             22.4 |    330        |                4.84 |           8.51 |          5.63  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       91.3 |             24.3 |    277        |                4.36 |           9.54 |          6.58  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      266   |             24.7 |    813        |                4.56 |           7.26 |         28.4   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       37.3 |             24.1 |    110        |                4.15 |           7.17 |          0.82  |        nan |                2 |               6.83 |
| Library + online update (bo)          |      108   |             22.2 |    330        |                4.84 |           8.44 |          5.52  |        nan |                2 |               8.63 |
| Raw GPS                               |       94.2 |             24.9 |    287        |                2.56 |           5.84 |        nan     |        nan |              nan |               4.96 |
| Baseline THETA0                       |       69.8 |             25   |    211        |                4.06 |           7.17 |          0.886 |          0 |              nan |               6.96 |
| Sage-Husa (adaptive R)                |      473   |             30.3 |      1.42e+03 |              224    |          58.2  |          1.27  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       69.9 |             25   |    211        |                4.06 |           7.18 |          0.88  |         18 |              nan |             nan    |
| Static (llm)                          |       74.8 |             26.3 |    227        |                3.23 |           6.01 |          7.79  |          0 |              nan |             nan    |
| Library (llm)                         |       53.6 |             23.5 |    161        |                3.28 |           7.41 |          1.58  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       86.8 |             24.2 |    264        |                3.33 |           7.62 |          1.72  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       53.9 |             25.9 |    162        |                3.3  |           6.54 |          3.12  |          2 |              nan |             nan    |
| Library + online update (llm)         |       53.4 |             23.4 |    161        |                3.28 |           7.33 |          1.58  |        nan |                2 |               6.27 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.13 |                     6.96 |                              7.89 |                 7.18 |
