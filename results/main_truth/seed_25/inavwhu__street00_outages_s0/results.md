# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       1.88 |             4.74 |          1.29 |               1.17  |           1.45 |         10.6   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.05 |             6.19 |          1.13 |               0.884 |           1.27 |          0.342 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       2.23 |             7.01 |          1.14 |               0.884 |           1.23 |          0.354 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.79 |            16.9  |          1.05 |               0.884 |           1.57 |         39.1   |          4 |              nan |             nan    |
| Static (bo)                           |       1.85 |             4.81 |          1.03 |               1.17  |           1.41 |         26.2   |          0 |              nan |             nan    |
| Library (bo)                          |       2.19 |             5.91 |          2.44 |               0.931 |           1.48 |          0.543 |          4 |              nan |             nan    |
| Library, true condition (bo)          |       2.04 |             5.89 |          2.14 |               0.924 |           1.26 |          0.552 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      14.3  |            50.4  |         14.3  |               1.2   |           2.84 |        146     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.58 |             3.76 |          1.14 |               0.884 |           1.28 |          0.168 |        nan |                2 |               3.06 |
| Library + online update (bo)          |       1.73 |             4.06 |          2.3  |               0.931 |           1.3  |          0.351 |        nan |                2 |               2.96 |
| Raw GPS                               |      12.3  |            14.6  |         44.1  |               0.866 |           1.2  |        nan     |        nan |              nan |               5.35 |
| Baseline THETA0                       |       2.14 |             6.33 |          2.23 |               0.891 |           1.25 |          8.38  |          0 |              nan |               3.12 |
| Sage-Husa (adaptive R)                |      62.8  |            33.4  |         94.4  |              98     |          59.5  |          5.4   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.49 |             7.85 |          2.26 |               0.891 |           1.28 |          0.757 |         68 |              nan |             nan    |
| Static (llm)                          |       2.48 |             7.62 |          2.69 |               0.89  |           1.29 |          5.58  |          0 |              nan |             nan    |
| Library (llm)                         |       1.67 |             4.03 |          1.89 |               0.887 |           1.28 |          0.392 |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.63 |             4.01 |          1.89 |               0.887 |           1.22 |          0.397 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      25.1  |            28.7  |         90.4  |               1.09  |           2.39 |         48.7   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.48 |             2.86 |          1.89 |               0.887 |           1.27 |          0.241 |        nan |                2 |               2.92 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.32 |                     3.12 |                              2.11 |                0.828 |
