# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.04 |             5.08 |         1.45  |               1.19  |           1.59 |          2.3   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.92 |             2.62 |         4.82  |               0.884 |           1.36 |          0.354 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.84 |             2.46 |         4.82  |               0.884 |           1.26 |          0.355 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      26    |            56.2  |        77.4   |               1.33  |           5.85 |         59.5   |          3 |              nan |             nan    |
| Static (bo)                           |       2.54 |             4.55 |         6.17  |               1.68  |           1.64 |          1.29  |          0 |              nan |             nan    |
| Library (bo)                          |       1.8  |             2.77 |         4.33  |               0.899 |           1.29 |          0.406 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.75 |             2.71 |         4.22  |               0.899 |           1.24 |          0.408 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      10.4  |            31.9  |        20.3   |               0.898 |           2.58 |        180     |          3 |              nan |             nan    |
| Library + online update (gwo)         |       1.81 |             1.96 |         4.74  |               0.884 |           1.31 |          0.271 |        nan |                2 |               2.52 |
| Library + online update (bo)          |       1.79 |             3.01 |         4.29  |               0.899 |           1.24 |          0.319 |        nan |                2 |               2.17 |
| Raw GPS                               |      12.4  |            16.1  |        44.1   |               0.866 |           1.22 |        nan     |        nan |              nan |               4.52 |
| Baseline THETA0                       |       2.36 |             6.78 |         2.25  |               0.891 |           1.5  |          7.95  |          0 |              nan |               2.29 |
| Sage-Husa (adaptive R)                |      12.8  |            46.4  |         2.06  |               0.896 |           3.03 |          2.55  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.82 |             3.91 |         2.26  |               0.891 |           1.48 |          0.229 |         66 |              nan |             nan    |
| Static (llm)                          |       2.07 |             5.47 |         1.45  |               0.973 |           1.53 |          2.85  |          0 |              nan |             nan    |
| Library (llm)                         |       1.53 |             3.02 |         0.766 |               0.899 |           1.4  |          0.332 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.46 |             2.98 |         0.757 |               0.899 |           1.31 |          0.332 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      25.1  |            40.4  |        84.1   |               1.48  |           4.63 |         62     |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.45 |             2.71 |         0.766 |               0.899 |           1.35 |          0.249 |        nan |                2 |               2.54 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.1 |                     2.29 |                              2.52 |                0.819 |
