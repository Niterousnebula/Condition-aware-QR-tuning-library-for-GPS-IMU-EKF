# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       4.25 |             14.9 |         2.36  |               0.882 |           1.33 |         26.5   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.41 |             14.9 |         1.7   |               0.89  |           1.93 |          7.02  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       3.8  |             13   |         1.6   |               0.889 |           1.56 |          0.258 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.26 |             14.9 |         1.77  |               0.89  |           1.44 |         12.6   |          0 |              nan |             nan    |
| Static (bo)                           |       4.34 |             14.9 |         4.07  |               0.902 |           1.34 |         97.2   |          0 |              nan |             nan    |
| Library (bo)                          |       4.38 |             14.9 |         0.95  |               0.896 |           1.89 |         21.7   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       3.67 |             12.5 |         0.649 |               0.898 |           1.56 |          0.392 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.23 |             14.9 |         1.69  |               0.895 |           1.34 |         53.3   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.41 |             14.9 |         1.7   |               0.89  |           1.93 |          7.02  |        nan |                1 |               4.72 |
| Library + online update (bo)          |       4.38 |             14.9 |         0.95  |               0.896 |           1.89 |         21.7   |        nan |                1 |               4.76 |
| Raw GPS                               |      12.3  |             14.7 |        44.1   |               0.866 |           1.23 |        nan     |        nan |              nan |               4.81 |
| Baseline THETA0                       |       4.43 |             14.8 |         2.29  |               0.891 |           1.99 |          1.7   |          0 |              nan |               4.44 |
| Sage-Husa (adaptive R)                |      49.7  |             14.8 |        69.2   |              75.7   |          48.4  |          5.39  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.43 |             14.8 |         2.29  |               0.891 |           1.99 |          1.7   |          0 |              nan |             nan    |
| Static (llm)                          |       4.24 |             14.9 |         1.49  |               0.889 |           1.38 |         18.9   |          0 |              nan |             nan    |
| Library (llm)                         |       4.43 |             14.9 |         2.21  |               0.892 |           1.94 |         22.6   |          0 |              nan |             nan    |
| Library, true condition (llm)         |       4.05 |             13.9 |         2.22  |               0.892 |           1.57 |          0.5   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.27 |             14.9 |         2.2   |               0.892 |           1.43 |         48.3   |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.43 |             14.9 |         2.21  |               0.892 |           1.94 |         22.6   |        nan |                1 |               4.74 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.76 |                     4.44 |                              1.32 |                0.957 |
