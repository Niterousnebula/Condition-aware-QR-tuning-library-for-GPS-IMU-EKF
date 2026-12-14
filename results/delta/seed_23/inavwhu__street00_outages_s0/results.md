# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.33 |            15    |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.55 |
| Baseline THETA0                       |       2.39 |             7.31 |          2.27 |               0.891 |           1.31 |          7.78  |          0 |              nan |               3.27 |
| Detector R (no tuning)                |       2.02 |             5.76 |          2.25 |               0.891 |           1.26 |          0.666 |         67 |              nan |             nan    |
| Static (llm)                          |       2.19 |             6.3  |          2.07 |               1.18  |           1.38 |          7.87  |          0 |              nan |             nan    |
| Library (llm)                         |       1.82 |             5.03 |          1.56 |               0.896 |           1.23 |          0.193 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.84 |             5.18 |          1.56 |               0.896 |           1.21 |          0.195 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.23 |            15    |          1.57 |               0.896 |           1.26 |          5.13  |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.63 |             4.14 |          1.56 |               0.896 |           1.21 |          0.135 |        nan |                2 |               2.67 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.37 |                     3.27 |                              1.69 |                0.845 |
