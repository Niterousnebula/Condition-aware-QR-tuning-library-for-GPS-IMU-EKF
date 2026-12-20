# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.97 |             2.43 |         9.93  |               1.21  |           1.34 |          1.55  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.35 |             2.5  |         1.35  |               0.893 |           1.21 |          0.168 |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       1.32 |             2.23 |         1.41  |               0.893 |           1.21 |          0.17  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       2.33 |             7.11 |         2.59  |               0.897 |           1.24 |          2.5   |          6 |              nan |             nan    |
| Static (bo)                           |       1.79 |             2.65 |         4.11  |               1.12  |           1.34 |          1.33  |          0 |              nan |             nan    |
| Library (bo)                          |       1.25 |             1.98 |         0.854 |               0.895 |           1.2  |          0.442 |          6 |              nan |             nan    |
| Library, true condition (bo)          |       1.23 |             1.86 |         0.851 |               0.895 |           1.2  |          0.444 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      11.8  |            43.3  |         1.79  |               0.896 |           1.91 |         86.3   |          6 |              nan |             nan    |
| Library + online update (gwo)         |       1.27 |             1.86 |         1.34  |               0.893 |           1.21 |          0.131 |        nan |                2 |               1.74 |
| Library + online update (bo)          |       1.24 |             1.79 |         0.853 |               0.895 |           1.22 |          0.405 |        nan |                2 |               1.56 |
| Raw GPS                               |      12    |            10.3  |        44.1   |               0.866 |           1.21 |        nan     |        nan |              nan |               4.38 |
| Baseline THETA0                       |       1.82 |             4.81 |         2.25  |               0.891 |           1.23 |          3.94  |          0 |              nan |               1.84 |
| Sage-Husa (adaptive R)                |       9.43 |            30.3  |         2.3   |               0.886 |           5.15 |          2.8   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.51 |             3.02 |         2.25  |               0.891 |           1.23 |          0.23  |         59 |              nan |             nan    |
| Static (llm)                          |       1.63 |             3.71 |         2.34  |               0.893 |           1.22 |          2.6   |          0 |              nan |             nan    |
| Library (llm)                         |       1.36 |             2.13 |         2.09  |               0.886 |           1.2  |          0.597 |          6 |              nan |             nan    |
| Library, true condition (llm)         |       1.34 |             1.94 |         2.1   |               0.886 |           1.2  |          0.601 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      11.7  |            42.3  |         3.02  |               0.885 |           2.52 |        169     |          6 |              nan |             nan    |
| Library + online update (llm)         |       1.29 |             1.42 |         2.1   |               0.886 |           1.2  |          0.566 |        nan |                2 |               1.67 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.997 |                     1.84 |                              2.01 |                0.824 |
