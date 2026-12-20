# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      11.9  |            11.7  |         43.1  |               2.39  |           2.03 |         32     |          0 |              nan |             nan    |
| Library (gwo)                         |      11.9  |            11.5  |         42.5  |               2.9   |           2.84 |          7.62  |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       3.14 |             9.52 |          4.63 |               0.891 |           1.46 |          0.377 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      11.8  |            12.6  |         41.8  |               2.94  |           2.6  |          9.23  |          2 |              nan |             nan    |
| Static (bo)                           |       9.31 |            10.7  |         33.3  |               0.887 |           1.27 |        135     |          0 |              nan |             nan    |
| Library (bo)                          |      22.4  |            12.1  |         84.1  |               1.5   |           1.47 |          3.3   |          6 |              nan |             nan    |
| Library, true condition (bo)          |       2.79 |             8.49 |          3.58 |               0.882 |           1.39 |          0.387 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      12.1  |            12.7  |         43.5  |               2.54  |           2    |         21.2   |          2 |              nan |             nan    |
| Library + online update (gwo)         |      22.3  |            12    |         83.6  |               1.47  |           1.79 |          2.59  |        nan |                2 |              10.2  |
| Library + online update (bo)          |      22.5  |            12.6  |         84.2  |               1.44  |           1.49 |          3.13  |        nan |                2 |              10.4  |
| Raw GPS                               |      12    |            10.6  |         44.1  |               0.866 |           1.21 |        nan     |        nan |              nan |               9.85 |
| Baseline THETA0                       |       2.98 |             9.3  |          2.17 |               0.891 |           1.64 |          4.61  |          0 |              nan |               9.71 |
| Sage-Husa (adaptive R)                |      63.6  |            34.3  |         96.5  |              98.7   |          60.1  |          6.91  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.99 |             9.25 |          2.2  |               0.891 |           1.7  |          2.43  |         51 |              nan |             nan    |
| Static (llm)                          |       3.05 |            10.2  |          1.66 |               0.887 |           1.34 |          9.35  |          0 |              nan |             nan    |
| Library (llm)                         |       2.96 |             9.41 |          1.91 |               0.894 |           1.57 |          2.76  |          6 |              nan |             nan    |
| Library, true condition (llm)         |       2.43 |             7.7  |          1.87 |               0.894 |           1.27 |          0.39  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.59 |            12.2  |          1.91 |               0.894 |           1.45 |          7.28  |          2 |              nan |             nan    |
| Library + online update (llm)         |       3    |             9.56 |          1.91 |               0.894 |           1.57 |          2.64  |        nan |                2 |               9.89 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             3.55 |                     9.71 |                              2.02 |                 1.38 |
