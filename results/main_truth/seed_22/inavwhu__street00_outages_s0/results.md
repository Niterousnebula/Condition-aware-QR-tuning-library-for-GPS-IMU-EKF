# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       1.98 |             5.51 |         0.764 |               1.23  |           1.4  |         5.86   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.81 |             4.68 |         1.57  |               0.878 |           1.34 |         0.224  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.71 |             4.45 |         1.56  |               0.878 |           1.26 |         0.233  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       6.7  |            23.1  |         1.69  |               0.877 |           2.61 |         4.7    |          5 |              nan |             nan    |
| Static (bo)                           |       1.97 |             5.51 |         0.979 |               1.19  |           1.37 |         0.762  |          0 |              nan |             nan    |
| Library (bo)                          |       1.79 |             4.6  |         1.9   |               0.9   |           1.3  |         0.191  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.72 |             4.36 |         1.89  |               0.9   |           1.25 |         0.181  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.97 |            15.7  |         1.85  |               0.9   |           2.81 |         3.59   |          5 |              nan |             nan    |
| Library + online update (gwo)         |       1.5  |             3.1  |         1.58  |               0.877 |           1.28 |         0.0881 |        nan |                2 |               1.46 |
| Library + online update (bo)          |       1.6  |             3.5  |         1.9   |               0.9   |           1.3  |         0.103  |        nan |                2 |               1.53 |
| Raw GPS                               |      12.3  |            14.3  |        44.1   |               0.866 |           1.22 |       nan      |        nan |              nan |               5.37 |
| Baseline THETA0                       |       2.25 |             6.68 |         2.23  |               0.891 |           1.32 |         7.31   |          0 |              nan |               2.35 |
| Sage-Husa (adaptive R)                |      62.1  |            44    |        92.8   |             115     |          57    |         6.91   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.64 |             8.33 |         2.26  |               0.891 |           1.37 |         0.625  |         66 |              nan |             nan    |
| Static (llm)                          |       1.92 |             5.24 |         1.59  |               1.05  |           1.34 |         2.67   |          0 |              nan |             nan    |
| Library (llm)                         |       1.68 |             3.88 |         2.25  |               0.883 |           1.27 |         0.26   |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.66 |             3.89 |         2.25  |               0.883 |           1.24 |         0.255  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.77 |            12    |         2.26  |               0.884 |           2.04 |         2.23   |          5 |              nan |             nan    |
| Library + online update (llm)         |       1.71 |             4.02 |         2.25  |               0.883 |           1.28 |         0.148  |        nan |                2 |               1.31 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.11 |                     2.35 |                              2.21 |                0.818 |
