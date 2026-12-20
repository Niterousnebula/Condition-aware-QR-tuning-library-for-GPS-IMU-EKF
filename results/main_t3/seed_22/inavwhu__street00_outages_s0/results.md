# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.44 |             2.57 |         7.22  |               1.74  |           1.46 |          3.11  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.6  |             3.32 |         2.74  |               0.893 |           1.21 |          0.518 |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       1.65 |             3.62 |         2.74  |               0.893 |           1.21 |          0.526 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       3.73 |            12.5  |         3.76  |               0.891 |           1.35 |        228     |          4 |              nan |             nan    |
| Static (bo)                           |       3.43 |             2.52 |        11.7   |               1.49  |           1.43 |          0.966 |          0 |              nan |             nan    |
| Library (bo)                          |       1.76 |             3.44 |         3.79  |               0.885 |           1.21 |          0.521 |          6 |              nan |             nan    |
| Library, true condition (bo)          |       1.79 |             3.71 |         3.77  |               0.885 |           1.21 |          0.529 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.24 |            12.4  |         8.7   |               0.881 |           1.36 |        235     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.53 |             2.83 |         2.74  |               0.893 |           1.22 |          0.463 |        nan |                2 |               1.99 |
| Library + online update (bo)          |       1.7  |             3.01 |         3.78  |               0.885 |           1.21 |          0.466 |        nan |                2 |               1.97 |
| Raw GPS                               |      12.3  |            14    |        44.1   |               0.866 |           1.2  |        nan     |        nan |              nan |               4.29 |
| Baseline THETA0                       |       2.54 |             8.17 |         2.25  |               0.891 |           1.22 |          6.01  |          0 |              nan |               2.16 |
| Sage-Husa (adaptive R)                |      71.2  |            32.7  |        96.3   |              94.8   |          70    |          3.65  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.67 |             3.93 |         2.24  |               0.891 |           1.25 |          0.305 |         64 |              nan |             nan    |
| Static (llm)                          |       1.66 |             3.91 |         2.27  |               0.908 |           1.24 |          1.41  |          0 |              nan |             nan    |
| Library (llm)                         |       1.4  |             3.05 |         0.763 |               0.899 |           1.21 |          1.18  |          6 |              nan |             nan    |
| Library, true condition (llm)         |       1.43 |             3.27 |         0.72  |               0.898 |           1.21 |          1.2   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      24.9  |            30.7  |        89.1   |               0.937 |           1.73 |        341     |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.34 |             2.64 |         0.777 |               0.899 |           1.21 |          1.13  |        nan |                2 |               1.86 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.03 |                     2.16 |                              2.23 |                0.772 |
