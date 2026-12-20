# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       1.88 |             3.46 |         4.34  |               1.01  |           1.27 |          1.02  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.28 |             2.26 |         0.702 |               0.909 |           1.21 |          0.316 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       1.27 |             2.2  |         0.686 |               0.909 |           1.21 |          0.288 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       5.58 |            17.9  |         1.49  |               0.917 |           3.03 |         17.2   |          4 |              nan |             nan    |
| Static (bo)                           |       1.79 |             3.58 |         3.66  |               0.954 |           1.26 |          0.685 |          0 |              nan |             nan    |
| Library (bo)                          |       1.69 |             2.52 |         4.11  |               0.902 |           1.21 |          0.418 |          4 |              nan |             nan    |
| Library, true condition (bo)          |       1.72 |             2.41 |         4.34  |               0.902 |           1.21 |          0.414 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.72 |            16.4  |         3.7   |               0.901 |           1.44 |        206     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.35 |             2.64 |         0.708 |               0.909 |           1.23 |          0.2   |        nan |                2 |               1.54 |
| Library + online update (bo)          |       1.81 |             3.49 |         4.12  |               0.902 |           1.21 |          0.296 |        nan |                2 |               1.44 |
| Raw GPS                               |      12.4  |            16    |        44.1   |               0.866 |           1.2  |        nan     |        nan |              nan |               4.19 |
| Baseline THETA0                       |       2.5  |             7.98 |         2.23  |               0.891 |           1.24 |          8.34  |          0 |              nan |               2.24 |
| Sage-Husa (adaptive R)                |       3.67 |            10.4  |         2.03  |               0.883 |           2.55 |          2.26  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.39 |             2.12 |         2.25  |               0.891 |           1.22 |          0.314 |         69 |              nan |             nan    |
| Static (llm)                          |       1.88 |             5.23 |         1.94  |               0.944 |           1.24 |          4.68  |          0 |              nan |             nan    |
| Library (llm)                         |       1.41 |             2.85 |         1.51  |               0.887 |           1.21 |          0.371 |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.4  |             2.8  |         1.51  |               0.887 |           1.2  |          0.354 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      24.1  |            14.2  |        90.1   |               0.929 |           1.58 |        106     |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.28 |             1.85 |         1.51  |               0.887 |           1.21 |          0.273 |        nan |                2 |               1.76 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.06 |                     2.24 |                               1.2 |                0.789 |
