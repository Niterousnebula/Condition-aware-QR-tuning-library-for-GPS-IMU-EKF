# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.16 |            14.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.37 |
| Baseline THETA0                       |       2.25 |             6.68 |          2.23 |               0.891 |           1.32 |          7.31  |          0 |              nan |               2.35 |
| Detector R (no tuning)                |       2.64 |             8.33 |          2.26 |               0.891 |           1.37 |          0.625 |         66 |              nan |             nan    |
| Static (llm)                          |       2.03 |             5.84 |          1.81 |               0.962 |           1.3  |          2     |          0 |              nan |             nan    |
| Library (llm)                         |       1.63 |             3.74 |          2.11 |               0.89  |           1.26 |          0.452 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.62 |             3.74 |          2.12 |               0.89  |           1.23 |          0.451 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      20.1  |            73.6  |          3.03 |               0.888 |           2.92 |         40.8   |          5 |              nan |             nan    |
| Library + online update (llm)         |       1.52 |             3    |          2.11 |               0.89  |           1.26 |          0.34  |        nan |                2 |               1.79 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.11 |                     2.35 |                              2.21 |                0.818 |
