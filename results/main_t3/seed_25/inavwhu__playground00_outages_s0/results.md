# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.14 |             4.59 |          4.08 |                1.54 |           1.55 |         0.884  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.67 |             3.86 |          1.91 |                1.48 |           1.35 |         0.18   |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       1.68 |             3.97 |          1.93 |                1.48 |           1.33 |         0.176  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       3.46 |            11.4  |          4.73 |                1.49 |           1.52 |         8.46   |          4 |              nan |             nan    |
| Static (bo)                           |       1.97 |             3.54 |          3.29 |                1.49 |           1.64 |         0.868  |          0 |              nan |             nan    |
| Library (bo)                          |       1.93 |             5.22 |          2.37 |                1.48 |           1.34 |         0.0991 |          4 |              nan |             nan    |
| Library, true condition (bo)          |       1.95 |             5.28 |          2.53 |                1.48 |           1.33 |         0.102  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       3.52 |            11.8  |          3.66 |                1.48 |           1.72 |         8.04   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.57 |             3.2  |          1.92 |                1.48 |           1.33 |         0.139  |        nan |                2 |               1.82 |
| Library + online update (bo)          |       1.76 |             4.26 |          2.38 |                1.48 |           1.32 |         0.0649 |        nan |                2 |               1.79 |
| Raw GPS                               |      12.9  |            22.7  |         44.1  |                1.49 |           1.35 |       nan      |        nan |              nan |               5.16 |
| Baseline THETA0                       |       4.18 |            15    |          2.51 |                1.44 |           1.68 |        20.2    |          0 |              nan |               2.37 |
| Sage-Husa (adaptive R)                |      57.6  |           146    |          4.37 |                1.17 |          48.3  |         4.94   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.47 |             8.14 |          1.66 |                1.48 |           1.37 |         0.394  |         49 |              nan |             nan    |
| Static (llm)                          |       2.11 |             5.67 |          2.97 |                1.45 |           1.43 |         3.8    |          0 |              nan |             nan    |
| Library (llm)                         |       1.67 |             3.89 |          1.82 |                1.48 |           1.34 |         0.147  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.66 |             3.91 |          1.83 |                1.48 |           1.33 |         0.143  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       2.92 |             9.98 |          1.97 |                1.48 |           1.44 |         6.66   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.59 |             3.39 |          1.82 |                1.48 |           1.34 |         0.109  |        nan |                2 |               1.78 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.07 |                     2.37 |                             0.924 |                0.746 |
