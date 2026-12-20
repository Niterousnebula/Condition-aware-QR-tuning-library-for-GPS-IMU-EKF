# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.55 |             5.53 |          5.99 |                1.44 |           1.56 |         2.93   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.29 |             4    |          5.88 |                1.49 |           1.47 |         0.185  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       2.29 |             4.02 |          5.97 |                1.49 |           1.43 |         0.204  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.51 |            14.6  |          6.36 |                1.49 |           2.11 |         4.81   |          3 |              nan |             nan    |
| Static (bo)                           |       2.03 |             5.13 |          1.5  |                1.5  |           1.63 |         0.392  |          0 |              nan |             nan    |
| Library (bo)                          |       1.8  |             3.37 |          3.29 |                1.49 |           1.43 |         0.554  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.78 |             3.38 |          3.21 |                1.49 |           1.42 |         0.577  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      19.9  |            69.7  |         32.7  |                1.51 |           3.2  |       656      |          3 |              nan |             nan    |
| Library + online update (gwo)         |       2.16 |             2.84 |          5.94 |                1.48 |           1.41 |         0.0798 |        nan |                2 |               1.8  |
| Library + online update (bo)          |       1.78 |             3.3  |          3.29 |                1.49 |           1.41 |         0.465  |        nan |                2 |               1.35 |
| Raw GPS                               |      12.2  |            14.9  |         44.1  |                1.49 |           1.52 |       nan      |        nan |              nan |               4.85 |
| Baseline THETA0                       |       2.17 |             6.23 |          1.86 |                1.49 |           1.5  |        10.8    |          0 |              nan |               2.02 |
| Sage-Husa (adaptive R)                |       2.03 |             5.19 |          2.45 |                1.49 |           1.51 |         1.38   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       3.87 |            14    |          2.37 |                1.49 |           1.48 |         1.03   |         53 |              nan |             nan    |
| Static (llm)                          |       2.14 |             5.71 |          2.01 |                1.47 |           1.6  |         2.41   |          0 |              nan |             nan    |
| Library (llm)                         |       2.59 |             3.02 |          7.93 |                1.49 |           1.45 |         0.586  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       2.57 |             3.01 |          7.91 |                1.49 |           1.42 |         0.607  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      22.4  |            87    |          6.92 |                1.5  |           3.36 |       679      |          3 |              nan |             nan    |
| Library + online update (llm)         |       2.55 |             2.79 |          7.92 |                1.49 |           1.42 |         0.485  |        nan |                2 |               1.4  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.998 |                     2.02 |                              1.57 |                0.767 |
