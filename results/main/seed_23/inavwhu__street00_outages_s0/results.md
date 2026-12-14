# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.18 |             5.61 |         2.58  |               1.99  |           1.51 |          3.26  |          0 |              nan |             nan    |
| Library (gwo)                         |       2.35 |             7.33 |         0.898 |               0.905 |           1.35 |          0.33  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       2.25 |             7.05 |         1.41  |               0.907 |           1.25 |          0.36  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       8.56 |            30.3  |         1.76  |               0.899 |           2.7  |         33.9   |          2 |              nan |             nan    |
| Static (bo)                           |       2.11 |             6.23 |         1.51  |               1.12  |           1.31 |          7.11  |          0 |              nan |             nan    |
| Library (bo)                          |       2.57 |             7.38 |         3.95  |               0.894 |           1.37 |          0.471 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       2.5  |             7.24 |         4.09  |               0.894 |           1.24 |          0.489 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.81 |            10.3  |        14.2   |               0.887 |           1.33 |        246     |          2 |              nan |             nan    |
| Library + online update (gwo)         |       1.96 |             5.91 |         0.882 |               0.905 |           1.22 |          0.184 |        nan |                2 |               3.06 |
| Library + online update (bo)          |       2.15 |             5.53 |         4.03  |               0.895 |           1.24 |          0.312 |        nan |                2 |               3.32 |
| Raw GPS                               |       4.33 |            15    |       nan     |               0.866 |           1.2  |        nan     |        nan |              nan |               5.55 |
| Baseline THETA0                       |       2.39 |             7.31 |         2.27  |               0.891 |           1.31 |          7.78  |          0 |              nan |               3.27 |
| Detector R (no tuning)                |       2.02 |             5.76 |         2.25  |               0.891 |           1.26 |          0.666 |         67 |              nan |             nan    |
| Static (llm)                          |       2.51 |             7.82 |         2.12  |               0.906 |           1.34 |          4.22  |          0 |              nan |             nan    |
| Library (llm)                         |       1.93 |             5.65 |         1.36  |               0.888 |           1.23 |          0.369 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.85 |             5.33 |         1.36  |               0.888 |           1.21 |          0.38  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      16    |            58.2  |         1.77  |               0.888 |           3.25 |        162     |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.66 |             4.4  |         1.36  |               0.888 |           1.2  |          0.25  |        nan |                2 |               3.42 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.37 |                     3.27 |                              1.69 |                0.845 |
