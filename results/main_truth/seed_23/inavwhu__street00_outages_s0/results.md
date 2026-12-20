# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.34 |             7.46 |         0.842 |               1     |           1.29 |        17      |          0 |              nan |             nan    |
| Library (gwo)                         |       1.64 |             4.35 |         1.01  |               0.899 |           1.21 |         0.167  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.61 |             4.22 |         1.01  |               0.9   |           1.21 |         0.168  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      10.4  |            38.3  |         1.2   |               0.91  |           1.4  |         6.78   |          2 |              nan |             nan    |
| Static (bo)                           |       2.68 |             6.84 |         5.93  |               1.01  |           1.26 |        37.5    |          0 |              nan |             nan    |
| Library (bo)                          |       2.13 |             5.29 |         3.76  |               0.876 |           1.34 |         0.128  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.98 |             4.79 |         3.78  |               0.878 |           1.23 |         0.129  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       5.68 |            20.1  |         3.92  |               0.912 |           1.44 |         2.43   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       1.62 |             4.25 |         1.01  |               0.898 |           1.21 |         0.114  |        nan |                2 |               2.76 |
| Library + online update (bo)          |       2.07 |             5.01 |         3.76  |               0.876 |           1.32 |         0.0739 |        nan |                2 |               2.67 |
| Raw GPS                               |      12.3  |            14.9  |        44.1   |               0.866 |           1.21 |       nan      |        nan |              nan |               5.55 |
| Baseline THETA0                       |       2.39 |             7.31 |         2.27  |               0.891 |           1.31 |         7.78   |          0 |              nan |               3.27 |
| Sage-Husa (adaptive R)                |      46.5  |           155    |         3.5   |               1.86  |          22.1  |         9.98   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.02 |             5.76 |         2.25  |               0.891 |           1.26 |         0.666  |         67 |              nan |             nan    |
| Static (llm)                          |       2.66 |             8.37 |         2.5   |               0.892 |           1.36 |        17.4    |          0 |              nan |             nan    |
| Library (llm)                         |       1.92 |             5.2  |         2.18  |               0.877 |           1.29 |         0.13   |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.86 |             5.06 |         2.18  |               0.877 |           1.22 |         0.134  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       6.48 |            21.8  |         2.2   |               0.878 |           2.94 |         4.23   |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.9  |             5.08 |         2.17  |               0.876 |           1.3  |         0.0953 |        nan |                2 |               2.8  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.37 |                     3.27 |                              1.69 |                0.845 |
