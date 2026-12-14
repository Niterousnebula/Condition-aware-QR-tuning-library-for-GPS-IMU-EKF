# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       3.07 |             5.15 |         8.8   |               1.83  |           1.56 |          1.87  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.65 |             4.37 |         0.909 |               0.911 |           1.23 |          0.254 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.63 |             4.3  |         0.876 |               0.911 |           1.22 |          0.241 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       2.03 |             5.98 |         0.653 |               0.905 |           1.33 |          3.8   |          3 |              nan |             nan    |
| Static (bo)                           |       2.09 |             4.85 |         2.33  |               2.18  |           1.6  |          0.91  |          0 |              nan |             nan    |
| Library (bo)                          |       1.34 |             2.59 |         0.841 |               0.915 |           1.21 |          0.445 |          2 |              nan |             nan    |
| Library, true condition (bo)          |       1.36 |             2.75 |         0.849 |               0.915 |           1.21 |          0.438 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      13.9  |            46.1  |         4.58  |               0.91  |           6.69 |        108     |          2 |              nan |             nan    |
| Library + online update (gwo)         |       1.37 |             2.84 |         0.949 |               0.911 |           1.21 |          0.141 |        nan |                2 |               2.41 |
| Library + online update (bo)          |       1.32 |             2.51 |         0.842 |               0.915 |           1.21 |          0.452 |        nan |                2 |               2.09 |
| Raw GPS                               |       3.63 |            12.4  |       nan     |               0.866 |           1.2  |        nan     |        nan |              nan |               5.2  |
| Baseline THETA0                       |       1.95 |             5.42 |         2.27  |               0.892 |           1.24 |          5.85  |          0 |              nan |               2.59 |
| Detector R (no tuning)                |       1.9  |             5.23 |         2.25  |               0.891 |           1.22 |          0.512 |         63 |              nan |             nan    |
| Static (llm)                          |       1.95 |             5.39 |         1.69  |               0.974 |           1.33 |          1.99  |          0 |              nan |             nan    |
| Library (llm)                         |       1.3  |             1.92 |         1.73  |               0.888 |           1.2  |          0.423 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.32 |             2.07 |         1.74  |               0.888 |           1.2  |          0.401 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      35.8  |           121    |        17.5   |               0.891 |          15.5  |         91.8   |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.3  |             1.9  |         1.73  |               0.888 |           1.2  |          0.385 |        nan |                2 |               2.11 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.15 |                     2.59 |                              3.77 |                0.791 |
