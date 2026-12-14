# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.06 |             4.62 |          1.84 |               2.32  |           1.66 |          4.52  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.61 |             3.68 |          1.49 |               0.893 |           1.32 |          0.263 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.55 |             3.57 |          1.49 |               0.893 |           1.25 |          0.274 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       6.25 |            18.1  |          4.57 |               0.899 |           4.06 |         19.7   |          5 |              nan |             nan    |
| Static (bo)                           |       2.55 |             4.67 |          5.82 |               2.36  |           1.69 |          0.665 |          0 |              nan |             nan    |
| Library (bo)                          |       2.21 |             3.95 |          5.58 |               0.9   |           1.38 |          0.35  |          2 |              nan |             nan    |
| Library, true condition (bo)          |       2.13 |             3.85 |          5.54 |               0.9   |           1.26 |          0.358 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      18.3  |            62.9  |          7.63 |               0.926 |           7.1  |        212     |          2 |              nan |             nan    |
| Library + online update (gwo)         |       1.44 |             2.67 |          1.5  |               0.893 |           1.29 |          0.13  |        nan |                2 |               1.36 |
| Library + online update (bo)          |       2.26 |             4.3  |          5.55 |               0.9   |           1.4  |          0.304 |        nan |                2 |               1.56 |
| Raw GPS                               |       4.16 |            14.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.37 |
| Baseline THETA0                       |       2.25 |             6.68 |          2.23 |               0.891 |           1.32 |          7.31  |          0 |              nan |               2.35 |
| Detector R (no tuning)                |       2.64 |             8.33 |          2.26 |               0.891 |           1.37 |          0.625 |         66 |              nan |             nan    |
| Static (llm)                          |       2    |             5.66 |          1.68 |               1.01  |           1.32 |          4.1   |          0 |              nan |             nan    |
| Library (llm)                         |       1.61 |             3.71 |          1.93 |               0.887 |           1.26 |          0.407 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.6  |             3.73 |          1.93 |               0.887 |           1.23 |          0.405 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      25    |            92.1  |          3.24 |               0.887 |           2.58 |         57.9   |          5 |              nan |             nan    |
| Library + online update (llm)         |       1.49 |             2.95 |          1.93 |               0.887 |           1.26 |          0.289 |        nan |                2 |               1.81 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.11 |                     2.35 |                              2.21 |                0.818 |
