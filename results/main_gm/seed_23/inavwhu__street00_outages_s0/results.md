# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      26.2  |            14    |        98.4   |               0.971 |           1.26 |        195     |          0 |              nan |             nan    |
| Library (gwo)                         |       3.5  |            11.4  |         1.18  |               1.04  |           1.78 |          2.85  |         14 |              nan |             nan    |
| Library, true condition (gwo)         |       1.83 |             4.88 |         1.08  |               1.04  |           1.35 |          0.455 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.52 |            16.1  |         1.2   |               1.05  |           1.35 |         10.4   |          2 |              nan |             nan    |
| Static (bo)                           |       3.89 |            13.8  |         0.957 |               0.896 |           1.21 |         84.4   |          0 |              nan |             nan    |
| Library (bo)                          |       3.62 |            11.9  |         1.79  |               0.907 |           1.73 |          1.93  |         14 |              nan |             nan    |
| Library, true condition (bo)          |       1.83 |             4.93 |         1.63  |               0.901 |           1.28 |          0.232 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.45 |            15.6  |         2.81  |               0.932 |           1.33 |          9.62  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       3.38 |            10.8  |         1.17  |               1.04  |           1.83 |          2.57  |        nan |                1 |               7.52 |
| Library + online update (bo)          |       3.5  |            11.3  |         1.75  |               0.905 |           1.8  |          1.78  |        nan |                1 |               7.54 |
| Raw GPS                               |      12.2  |            13.4  |        44.1   |               0.866 |           1.2  |        nan     |        nan |              nan |               7.49 |
| Baseline THETA0                       |       4.02 |            13.7  |         2.26  |               0.892 |           1.57 |          5.09  |          0 |              nan |               7.55 |
| Sage-Husa (adaptive R)                |     135    |           370    |       109     |             109     |          91.4  |         21.2   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4    |            13.6  |         2.22  |               0.891 |           1.59 |          2.94  |         55 |              nan |             nan    |
| Static (llm)                          |       3.96 |            13.8  |         1.9   |               0.892 |           1.38 |         16.5   |          0 |              nan |             nan    |
| Library (llm)                         |       4.41 |            14.5  |         2.01  |               0.885 |           2.15 |          3.47  |         14 |              nan |             nan    |
| Library, true condition (llm)         |       2.59 |             8.44 |         1.95  |               0.885 |           1.23 |          0.374 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.83 |            13.1  |         2.12  |               0.885 |           1.53 |          8.45  |          2 |              nan |             nan    |
| Library + online update (llm)         |       4.36 |            14.1  |         2.03  |               0.885 |           2.27 |          3.3   |        nan |                1 |               7.87 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             2.86 |                     7.55 |                              2.19 |                 1.33 |
