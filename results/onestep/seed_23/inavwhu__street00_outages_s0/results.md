# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.33 |            15    |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.55 |
| Baseline THETA0                       |       2.39 |             7.31 |          2.27 |               0.891 |           1.31 |          7.78  |          0 |              nan |               3.27 |
| Detector R (no tuning)                |       2.02 |             5.76 |          2.25 |               0.891 |           1.26 |          0.666 |         67 |              nan |             nan    |
| Static (llm)                          |       3.59 |             5.9  |         11.2  |               1.38  |           1.39 |          5.94  |          0 |              nan |             nan    |
| Library (llm)                         |       1.93 |             5.53 |          1.68 |               0.884 |           1.24 |          0.321 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.86 |             5.29 |          1.68 |               0.884 |           1.21 |          0.33  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      10.6  |            38.1  |          2.04 |               0.885 |           2.74 |        136     |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.68 |             4.38 |          1.68 |               0.884 |           1.21 |          0.222 |        nan |                2 |               3.27 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.37 |                     3.27 |                              1.69 |                0.845 |
