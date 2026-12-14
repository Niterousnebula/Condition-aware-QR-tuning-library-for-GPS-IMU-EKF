# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.63 |            12.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.2  |
| Baseline THETA0                       |       1.95 |             5.42 |          2.27 |               0.892 |           1.24 |          5.85  |          0 |              nan |               2.59 |
| Detector R (no tuning)                |       1.9  |             5.23 |          2.25 |               0.891 |           1.22 |          0.512 |         63 |              nan |             nan    |
| Static (llm)                          |       2.02 |             5.65 |          2.14 |               0.939 |           1.31 |          5.13  |          0 |              nan |             nan    |
| Library (llm)                         |       1.35 |             2.11 |          2.03 |               0.888 |           1.21 |          0.788 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.36 |             2.2  |          2.03 |               0.888 |           1.2  |          0.765 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      49.9  |           168    |         37.1  |               1.41  |          20    |        208     |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.35 |             2.08 |          2.02 |               0.888 |           1.2  |          0.75  |        nan |                2 |               2.28 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.15 |                     2.59 |                              3.77 |                0.791 |
