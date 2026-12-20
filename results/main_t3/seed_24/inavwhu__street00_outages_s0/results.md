# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       1.61 |             2.87 |          2.79 |               1.27  |           1.3  |          2.3   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.4  |             2.56 |          1.92 |               0.886 |           1.21 |          0.217 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.38 |             2.45 |          1.92 |               0.886 |           1.2  |          0.224 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       6.84 |            24.4  |          1.91 |               0.886 |           1.96 |         12.7   |          4 |              nan |             nan    |
| Static (bo)                           |       1.73 |             2.85 |          3.84 |               1.06  |           1.28 |          0.71  |          0 |              nan |             nan    |
| Library (bo)                          |       1.43 |             2.25 |          2.49 |               0.894 |           1.21 |          0.392 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.42 |             2.17 |          2.55 |               0.894 |           1.21 |          0.402 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       7.74 |            25.8  |          6.71 |               0.909 |           3.14 |        180     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.34 |             2.07 |          1.92 |               0.885 |           1.21 |          0.138 |        nan |                2 |               2.16 |
| Library + online update (bo)          |       1.4  |             1.97 |          2.48 |               0.894 |           1.21 |          0.302 |        nan |                2 |               1.86 |
| Raw GPS                               |      12.2  |            13.5  |         44.1  |               0.866 |           1.2  |        nan     |        nan |              nan |               5.11 |
| Baseline THETA0                       |       1.92 |             5.31 |          2.25 |               0.891 |           1.24 |          5.83  |          0 |              nan |               2.35 |
| Sage-Husa (adaptive R)                |      45.1  |            95.6  |         56    |              21.6   |          37.1  |         15.2   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.68 |             4.01 |          2.24 |               0.891 |           1.25 |          0.442 |         68 |              nan |             nan    |
| Static (llm)                          |       1.6  |             3.7  |          1.78 |               0.976 |           1.26 |          1.23  |          0 |              nan |             nan    |
| Library (llm)                         |       1.44 |             2.78 |          2.01 |               0.887 |           1.21 |          0.214 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.43 |             2.72 |          2.01 |               0.887 |           1.2  |          0.222 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       5.29 |            18.9  |          2.01 |               0.887 |           1.4  |          8.87  |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.35 |             2.08 |          2.01 |               0.887 |           1.21 |          0.12  |        nan |                2 |               2.14 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.09 |                     2.35 |                              1.98 |                0.791 |
