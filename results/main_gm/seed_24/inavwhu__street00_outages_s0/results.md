# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       4.68 |             16.3 |         4.31  |               0.956 |           1.23 |         16.2   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.13 |             14.5 |         0.775 |               0.893 |           1.4  |          1.67  |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       3.38 |             11.7 |         0.813 |               0.893 |           1.25 |          0.438 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       5.26 |             18.6 |         2.2   |               0.896 |           1.61 |         38.9   |          4 |              nan |             nan    |
| Static (bo)                           |       5.57 |             16.3 |        12.3   |               0.962 |           1.24 |         16.1   |          0 |              nan |             nan    |
| Library (bo)                          |       4.48 |             13.9 |         8.03  |               0.904 |           1.37 |          1.55  |          6 |              nan |             nan    |
| Library, true condition (bo)          |       3.38 |             10.7 |         5.06  |               0.904 |           1.26 |          0.447 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       5.62 |             16.4 |        12     |               0.906 |           1.52 |         73.5   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       4.14 |             14.5 |         0.757 |               0.895 |           1.41 |          1.61  |        nan |                2 |               4.49 |
| Library + online update (bo)          |       4.46 |             13.8 |         7.99  |               0.904 |           1.38 |          1.49  |        nan |                2 |               4.49 |
| Raw GPS                               |      12.4  |             15.7 |        44.1   |               0.866 |           1.2  |        nan     |        nan |              nan |               4.5  |
| Baseline THETA0                       |       4.8  |             16.9 |         2.29  |               0.892 |           1.52 |          3.46  |          0 |              nan |               4.85 |
| Sage-Husa (adaptive R)                |       5.59 |             17.5 |         2.24  |               0.88  |           3.21 |          3.4   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.84 |             16.9 |         2.26  |               0.892 |           1.68 |          1.9   |         50 |              nan |             nan    |
| Static (llm)                          |       4.61 |             16.5 |         1.8   |               0.885 |           1.25 |         14.6   |          0 |              nan |             nan    |
| Library (llm)                         |       4.2  |             14.7 |         2.14  |               0.888 |           1.41 |          2.73  |          6 |              nan |             nan    |
| Library, true condition (llm)         |       3.67 |             12.7 |         2.14  |               0.888 |           1.25 |          0.679 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       5.07 |             17.7 |         2.25  |               0.888 |           1.74 |         83.9   |          4 |              nan |             nan    |
| Library + online update (llm)         |       4.16 |             14.5 |         2.14  |               0.888 |           1.39 |          2.62  |        nan |                2 |               4.63 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.83 |                     4.85 |                              1.36 |                0.836 |
