# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.9  |             7.56 |          5.98 |               0.901 |           1.45 |         6.31   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.57 |             7.64 |          2.69 |               0.889 |           1.48 |         0.954  |          8 |              nan |             nan    |
| Library, true condition (gwo)         |       1.98 |             5.33 |          2.67 |               0.889 |           1.27 |         0.162  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       2.66 |             8.4  |          2.7  |               0.889 |           1.31 |         1.99   |          2 |              nan |             nan    |
| Static (bo)                           |       2.61 |             7.59 |          3.93 |               0.887 |           1.35 |         3.42   |          0 |              nan |             nan    |
| Library (bo)                          |       2.59 |             7.77 |          2.87 |               0.885 |           1.43 |         0.736  |          8 |              nan |             nan    |
| Library, true condition (bo)          |       2.11 |             5.72 |          3.14 |               0.882 |           1.28 |         0.0727 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       2.57 |             8.32 |          1.65 |               0.901 |           1.27 |         4.11   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       2.6  |             7.72 |          2.69 |               0.889 |           1.51 |         0.936  |        nan |                1 |               3.68 |
| Library + online update (bo)          |       2.6  |             7.8  |          2.88 |               0.885 |           1.44 |         0.717  |        nan |                1 |               3.45 |
| Raw GPS                               |      11.9  |             8.18 |         44.1  |               0.866 |           1.22 |       nan      |        nan |              nan |               3.57 |
| Baseline THETA0                       |       2.36 |             7.03 |          2.21 |               0.891 |           1.4  |         2.79   |          0 |              nan |               3.49 |
| Sage-Husa (adaptive R)                |      59.4  |            58.2  |         81.7  |             102     |          54.6  |        10.8    |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.39 |             7.24 |          2.23 |               0.891 |           1.36 |         1.83   |         60 |              nan |             nan    |
| Static (llm)                          |       2.72 |             8.69 |          2.16 |               0.879 |           1.36 |         8.72   |          0 |              nan |             nan    |
| Library (llm)                         |       2.55 |             7.22 |          2.06 |               0.887 |           1.71 |         1.34   |          8 |              nan |             nan    |
| Library, true condition (llm)         |       2.04 |             5.6  |          2.13 |               0.887 |           1.36 |         0.192  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       2.43 |             7.37 |          2.11 |               0.887 |           1.41 |         2.3    |          2 |              nan |             nan    |
| Library + online update (llm)         |       2.59 |             7.26 |          2.06 |               0.887 |           1.76 |         1.3    |        nan |                1 |               3.46 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.43 |                     3.49 |                               2.8 |                0.844 |
