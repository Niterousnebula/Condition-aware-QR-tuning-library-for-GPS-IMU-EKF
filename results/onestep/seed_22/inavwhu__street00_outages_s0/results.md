# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.16 |            14.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.37 |
| Baseline THETA0                       |       2.25 |             6.68 |          2.23 |               0.891 |           1.32 |          7.31  |          0 |              nan |               2.35 |
| Detector R (no tuning)                |       2.64 |             8.33 |          2.26 |               0.891 |           1.37 |          0.625 |         66 |              nan |             nan    |
| Static (llm)                          |       2.07 |             6.01 |          1.86 |               0.953 |           1.3  |          2.56  |          0 |              nan |             nan    |
| Library (llm)                         |       1.49 |             2.91 |          1.89 |               0.887 |           1.28 |          0.339 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.46 |             2.87 |          1.89 |               0.887 |           1.23 |          0.327 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      42.1  |           156    |          4.15 |               0.887 |           3.78 |         71.1   |          5 |              nan |             nan    |
| Library + online update (llm)         |       1.47 |             2.76 |          1.89 |               0.887 |           1.27 |          0.282 |        nan |                2 |               2.1  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.11 |                     2.35 |                              2.21 |                0.818 |
