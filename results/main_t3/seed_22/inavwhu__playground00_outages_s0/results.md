# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       3.92 |             9.33 |          6.15 |                1.51 |           2.92 |         0.71   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.74 |             4.33 |          1.26 |                1.49 |           1.39 |         0.214  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       1.73 |             4.47 |          1.29 |                1.49 |           1.35 |         0.227  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       6.61 |            23.7  |          6.42 |                1.5  |           2.3  |        40.9    |          4 |              nan |             nan    |
| Static (bo)                           |       2.75 |             4.03 |          7.97 |                1.28 |           1.6  |         0.0111 |          0 |              nan |             nan    |
| Library (bo)                          |       1.83 |             4.85 |          1.62 |                1.49 |           1.38 |         0.18   |          4 |              nan |             nan    |
| Library, true condition (bo)          |       1.84 |             5.05 |          1.63 |                1.49 |           1.34 |         0.191  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      14.3  |            55.8  |          1.76 |                1.48 |           1.7  |        34.2    |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.69 |             4.02 |          1.25 |                1.49 |           1.4  |         0.164  |        nan |                2 |               2.27 |
| Library + online update (bo)          |       1.79 |             4.57 |          1.61 |                1.49 |           1.39 |         0.149  |        nan |                2 |               2.15 |
| Raw GPS                               |      12.2  |            14.7  |         44.1  |                1.49 |           1.38 |       nan      |        nan |              nan |               8.36 |
| Baseline THETA0                       |       2.6  |             7.53 |          4.75 |                1.44 |           1.35 |         9.95   |          0 |              nan |               5.63 |
| Sage-Husa (adaptive R)                |       6.65 |            24.5  |          2.26 |                1.49 |           2.42 |         8.31   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.6  |             2.96 |          2.39 |                1.46 |           1.36 |         1.09   |         58 |              nan |             nan    |
| Static (llm)                          |       3.02 |             8.81 |          2.54 |                1.4  |           2.07 |         6.5    |          0 |              nan |             nan    |
| Library (llm)                         |       1.78 |             4.41 |          1.78 |                1.48 |           1.4  |         0.186  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.74 |             4.32 |          1.79 |                1.48 |           1.35 |         0.197  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      18.2  |            70.4  |          2.67 |                1.48 |           3.71 |        28.7    |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.7  |             3.89 |          1.79 |                1.48 |           1.4  |         0.149  |        nan |                2 |               1.53 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             2.06 |                     5.63 |                              1.41 |                0.778 |
