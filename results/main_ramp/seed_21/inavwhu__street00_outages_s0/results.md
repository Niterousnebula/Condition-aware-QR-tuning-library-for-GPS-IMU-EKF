# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       4.28 |             15.1 |         1.81  |               0.884 |           1.32 |         20.6   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.44 |             15.1 |         1.17  |               0.887 |           1.9  |         20.4   |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       3.82 |             13.1 |         1.3   |               0.887 |           1.53 |          0.414 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.27 |             15.1 |         1.2   |               0.887 |           1.33 |         47.2   |          0 |              nan |             nan    |
| Static (bo)                           |       5.3  |             15.1 |        12     |               0.904 |           1.3  |        103     |          0 |              nan |             nan    |
| Library (bo)                          |       4.42 |             15.1 |         0.702 |               0.891 |           1.87 |         19.9   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       3.96 |             13.4 |         2.8   |               0.888 |           1.53 |          0.474 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.27 |             15.1 |         1.52  |               0.895 |           1.3  |         71.4   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.44 |             15.1 |         1.17  |               0.887 |           1.9  |         20.4   |        nan |                1 |               4.71 |
| Library + online update (bo)          |       4.42 |             15.1 |         0.702 |               0.891 |           1.87 |         19.9   |        nan |                1 |               4.7  |
| Raw GPS                               |      12.3  |             14.9 |        44.1   |               0.866 |           1.23 |        nan     |        nan |              nan |               4.77 |
| Baseline THETA0                       |       4.43 |             15   |         2.3   |               0.891 |           1.87 |          1.56  |          0 |              nan |               4.39 |
| Sage-Husa (adaptive R)                |      61.3  |             15.1 |        50.9   |              24.3   |          65.5  |          5.13  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.43 |             15   |         2.3   |               0.891 |           1.87 |          1.56  |          0 |              nan |             nan    |
| Static (llm)                          |       4.29 |             15.1 |         1.63  |               0.884 |           1.37 |         21.7   |          0 |              nan |             nan    |
| Library (llm)                         |       4.51 |             15.1 |         2.37  |               0.883 |           1.98 |          5.22  |          0 |              nan |             nan    |
| Library, true condition (llm)         |       4.17 |             14.2 |         1.56  |               0.883 |           1.71 |          0.28  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.37 |             15.1 |         2.81  |               0.884 |           1.48 |          7.66  |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.51 |             15.1 |         2.37  |               0.883 |           1.98 |          5.22  |        nan |                1 |               4.7  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.79 |                     4.39 |                              1.36 |                 1.05 |
