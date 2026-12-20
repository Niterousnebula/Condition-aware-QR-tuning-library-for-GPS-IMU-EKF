# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       3.36 |             7.31 |          8.71 |               1.61  |           1.58 |          9.14  |          0 |              nan |             nan    |
| Library (gwo)                         |       2.29 |             6.93 |          1.51 |               0.895 |           1.37 |          0.277 |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       2.08 |             6.25 |          1.5  |               0.895 |           1.25 |          0.294 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       3.37 |            11.5  |          1.64 |               0.894 |           1.35 |          4.32  |          4 |              nan |             nan    |
| Static (bo)                           |       2.5  |             7.85 |          1.67 |               1     |           1.37 |        268     |          0 |              nan |             nan    |
| Library (bo)                          |       2.26 |             6.78 |          1.62 |               0.889 |           1.36 |          0.294 |          6 |              nan |             nan    |
| Library, true condition (bo)          |       2    |             5.89 |          1.58 |               0.889 |           1.24 |          0.312 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       6.87 |            24.4  |          2.57 |               0.88  |           2.04 |         18.3   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.93 |             5.61 |          1.49 |               0.896 |           1.24 |          0.134 |        nan |                2 |               1.77 |
| Library + online update (bo)          |       1.91 |             5.46 |          1.55 |               0.889 |           1.24 |          0.145 |        nan |                2 |               1.72 |
| Raw GPS                               |      12.4  |            15.7  |         44.1  |               0.866 |           1.21 |        nan     |        nan |              nan |               5.04 |
| Baseline THETA0                       |       2.73 |             8.91 |          2.25 |               0.891 |           1.24 |          7.99  |          0 |              nan |               2.46 |
| Sage-Husa (adaptive R)                |      20    |            45.4  |          6.74 |               2.57  |          17.3  |          4.08  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.12 |             6.15 |          2.25 |               0.891 |           1.28 |          0.278 |         65 |              nan |             nan    |
| Static (llm)                          |       2.69 |             8.74 |          1.9  |               0.936 |           1.31 |          8.6   |          0 |              nan |             nan    |
| Library (llm)                         |       2.19 |             6.6  |          1.98 |               0.888 |           1.26 |          0.32  |          6 |              nan |             nan    |
| Library, true condition (llm)         |       2.15 |             6.49 |          1.98 |               0.888 |           1.23 |          0.337 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       8.7  |            30.1  |          1.99 |               0.888 |           3.36 |         15.8   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.85 |             5.11 |          1.98 |               0.888 |           1.22 |          0.178 |        nan |                2 |               1.94 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.14 |                     2.46 |                              2.55 |                0.817 |
