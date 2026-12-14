# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.63 |            12.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.2  |
| Baseline THETA0                       |       1.95 |             5.42 |          2.27 |               0.892 |           1.24 |          5.85  |          0 |              nan |               2.59 |
| Detector R (no tuning)                |       1.9  |             5.23 |          2.25 |               0.891 |           1.22 |          0.512 |         63 |              nan |             nan    |
| Static (llm)                          |       1.9  |             5.14 |          1.62 |               1.04  |           1.34 |          1.69  |          0 |              nan |             nan    |
| Library (llm)                         |       1.71 |             3.2  |          3.35 |               0.879 |           1.29 |          0.303 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.58 |             2.59 |          3.35 |               0.879 |           1.21 |          0.278 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      27.5  |            72.1  |         66.3  |               1.2   |           9.25 |         60.3   |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.68 |             3.09 |          3.35 |               0.879 |           1.27 |          0.265 |        nan |                2 |               3.31 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.15 |                     2.59 |                              3.77 |                0.791 |
