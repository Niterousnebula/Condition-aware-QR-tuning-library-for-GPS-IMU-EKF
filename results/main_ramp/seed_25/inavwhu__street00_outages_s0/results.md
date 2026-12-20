# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       4.27 |             15   |         2.05  |               0.887 |           1.35 |         29.4   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.4  |             15   |         0.704 |               0.888 |           1.88 |         14.4   |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       3.42 |             11.5 |         1.19  |               0.887 |           1.53 |          0.368 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.23 |             15   |         0.658 |               0.888 |           1.31 |         32.9   |          0 |              nan |             nan    |
| Static (bo)                           |       4.26 |             15   |         1.8   |               0.885 |           1.35 |         30.8   |          0 |              nan |             nan    |
| Library (bo)                          |       5.01 |             15   |         9.09  |               0.887 |           1.87 |         23.8   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       3.57 |             11.7 |         3.49  |               0.89  |           1.51 |          0.541 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       6.53 |             15   |        18.9   |               0.892 |           1.3  |         77.6   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.4  |             15   |         0.704 |               0.888 |           1.88 |         14.4   |        nan |                1 |               5.95 |
| Library + online update (bo)          |       5.01 |             15   |         9.09  |               0.887 |           1.87 |         23.8   |        nan |                1 |               5.96 |
| Raw GPS                               |      12.3  |             14.8 |        44.1   |               0.866 |           1.23 |        nan     |        nan |              nan |               6.02 |
| Baseline THETA0                       |       4.55 |             15   |         2.45  |               0.891 |           2.15 |          1.87  |          0 |              nan |               5.74 |
| Sage-Husa (adaptive R)                |      64.9  |             15   |        54.8   |              57     |          68.5  |         11.8   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.55 |             15   |         2.45  |               0.891 |           2.15 |          1.87  |          0 |              nan |             nan    |
| Static (llm)                          |       4.37 |             14.9 |         2.99  |               0.891 |           1.63 |          9     |          0 |              nan |             nan    |
| Library (llm)                         |       4.46 |             15   |         2.23  |               0.891 |           1.92 |         36.1   |          0 |              nan |             nan    |
| Library, true condition (llm)         |       3.6  |             12   |         2     |               0.891 |           1.65 |          0.606 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.29 |             15   |         2.35  |               0.89  |           1.36 |         71.2   |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.46 |             15   |         2.23  |               0.891 |           1.92 |         36.1   |        nan |                1 |               5.97 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             2.29 |                     5.74 |                              1.88 |                 1.26 |
