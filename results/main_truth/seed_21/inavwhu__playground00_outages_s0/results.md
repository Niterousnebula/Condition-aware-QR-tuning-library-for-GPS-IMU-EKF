# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       3.01 |             9.15 |          4.75 |                1.49 |           1.57 |         3.51   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.17 |             6.83 |          1.68 |                1.48 |           1.31 |         0.152  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       2.19 |             6.92 |          1.67 |                1.48 |           1.32 |         0.154  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       3.48 |            10.4  |          1.91 |                1.48 |           2.4  |        24.7    |          2 |              nan |             nan    |
| Static (bo)                           |       2.89 |             9.23 |          2.95 |                1.29 |           1.62 |        40.1    |          0 |              nan |             nan    |
| Library (bo)                          |       2.67 |             7.03 |          5.96 |                1.5  |           1.32 |         0.343  |          2 |              nan |             nan    |
| Library, true condition (bo)          |       2.67 |             7.12 |          5.84 |                1.5  |           1.32 |         0.35   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      13.7  |            50    |         18    |                1.7  |           2.17 |       547      |          2 |              nan |             nan    |
| Library + online update (gwo)         |       2.2  |             6.94 |          1.68 |                1.48 |           1.33 |         0.0992 |        nan |                2 |               3.87 |
| Library + online update (bo)          |       2.68 |             7    |          5.97 |                1.5  |           1.34 |         0.284  |        nan |                2 |               2.6  |
| Raw GPS                               |      12.3  |            16.2  |         44.1  |                1.49 |           1.46 |       nan      |        nan |              nan |               5.02 |
| Baseline THETA0                       |       2.59 |             8.6  |          1.42 |                1.47 |           1.44 |        11.7    |          0 |              nan |               2.48 |
| Sage-Husa (adaptive R)                |       6.47 |            17.6  |          1.56 |                1.49 |           5.1  |         1.64   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.28 |             6.76 |          1.84 |                1.47 |           1.53 |         0.441  |         54 |              nan |             nan    |
| Static (llm)                          |       2.71 |             9.09 |          1.31 |                1.47 |           1.47 |         4.49   |          0 |              nan |             nan    |
| Library (llm)                         |       1.96 |             5.76 |          1.53 |                1.49 |           1.32 |         0.348  |          2 |              nan |             nan    |
| Library, true condition (llm)         |       1.96 |             5.76 |          1.5  |                1.49 |           1.32 |         0.358  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.29 |            13.9  |          6.18 |                1.5  |           2    |       101      |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.96 |             5.8  |          1.49 |                1.49 |           1.32 |         0.225  |        nan |                2 |               2.95 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.1 |                     2.48 |                              1.52 |                0.751 |
