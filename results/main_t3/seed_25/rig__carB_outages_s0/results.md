# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      101   |             7.29 |    309        |                5.48 |           8.04 |          8.86  |          0 |              nan |             nan    |
| Library (gwo)                         |       60.7 |             6.85 |    184        |                4.87 |           7.95 |          1.64  |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       64.5 |             7.3  |    196        |                4.79 |           8.24 |          2.14  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       42.4 |             6.89 |    128        |                4.79 |           7.58 |          2.83  |          3 |              nan |             nan    |
| Static (bo)                           |       98.2 |            10.2  |    300        |                3.46 |           6.51 |        349     |          0 |              nan |             nan    |
| Library (bo)                          |       43.8 |             7.12 |    132        |                5.36 |           7.66 |          0.971 |          5 |              nan |             nan    |
| Library, true condition (bo)          |       50   |             7.63 |    151        |                5.34 |           8.19 |          1.3   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       45.9 |             7.34 |    139        |                5.35 |           7.79 |          1.41  |          3 |              nan |             nan    |
| Library + online update (gwo)         |       65.1 |             6.33 |    198        |                4.76 |           8.52 |          1.61  |        nan |                2 |               9.46 |
| Library + online update (bo)          |       47.1 |             6.3  |    142        |                5.49 |           8.14 |          0.988 |        nan |                2 |               8.19 |
| Raw GPS                               |       93.9 |            14.1  |    287        |                2.56 |           5.88 |        nan     |        nan |              nan |               6.53 |
| Baseline THETA0                       |       67.1 |             8.46 |    204        |                3.96 |           6.94 |          1.03  |          0 |              nan |               7.17 |
| Sage-Husa (adaptive R)                |      363   |             8.07 |      1.11e+03 |               63.9  |          36.9  |          1     |          0 |              nan |             nan    |
| Detector R (no tuning)                |       67.2 |             6.78 |    205        |                3.97 |           7.08 |          0.738 |         38 |              nan |             nan    |
| Static (llm)                          |      110   |             6.1  |    334        |                7.74 |          10.2  |          8.09  |          0 |              nan |             nan    |
| Library (llm)                         |      106   |             7.69 |    323        |                5.99 |           8.36 |          8.39  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      100   |             6.78 |    306        |                6.01 |           8.78 |          8.96  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      108   |             7.58 |    329        |                5.98 |           7.85 |         10.6   |          3 |              nan |             nan    |
| Library + online update (llm)         |       98.9 |             8.12 |    302        |                6.02 |           8.28 |          8.4   |        nan |                2 |              10.1  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.22 |                     7.17 |                              8.97 |                 7.23 |
