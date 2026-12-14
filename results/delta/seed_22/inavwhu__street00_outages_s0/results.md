# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.16 |            14.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.37 |
| Baseline THETA0                       |       2.25 |             6.68 |          2.23 |               0.891 |           1.32 |          7.31  |          0 |              nan |               2.35 |
| Detector R (no tuning)                |       2.64 |             8.33 |          2.26 |               0.891 |           1.37 |          0.625 |         66 |              nan |             nan    |
| Static (llm)                          |       1.75 |             3.97 |          1.28 |               1.34  |           1.45 |          0.864 |          0 |              nan |             nan    |
| Library (llm)                         |       1.36 |             2    |          1.76 |               0.89  |           1.26 |          0.18  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.33 |             2    |          1.76 |               0.89  |           1.22 |          0.166 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       5.74 |            17.1  |          1.65 |               0.89  |           3.73 |          6.74  |          5 |              nan |             nan    |
| Library + online update (llm)         |       1.35 |             2.01 |          1.76 |               0.89  |           1.25 |          0.132 |        nan |                2 |               1.43 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.11 |                     2.35 |                              2.21 |                0.818 |
