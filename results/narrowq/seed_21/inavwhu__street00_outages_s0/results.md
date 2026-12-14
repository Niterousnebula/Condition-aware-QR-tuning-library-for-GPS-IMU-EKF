# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.63 |            12.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.2  |
| Baseline THETA0                       |       1.95 |             5.42 |          2.27 |               0.892 |           1.24 |          5.85  |          0 |              nan |               2.59 |
| Detector R (no tuning)                |       1.9  |             5.23 |          2.25 |               0.891 |           1.22 |          0.512 |         63 |              nan |             nan    |
| Static (llm)                          |       1.93 |             5.29 |          1.59 |               0.985 |           1.34 |          1.23  |          0 |              nan |             nan    |
| Library (llm)                         |       1.33 |             2.01 |          1.97 |               0.884 |           1.2  |          0.22  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.36 |             2.19 |          1.97 |               0.884 |           1.2  |          0.193 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      33    |            73.5  |         95.4  |               1.59  |           8.8  |         27.6   |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.33 |             1.98 |          1.97 |               0.884 |           1.2  |          0.182 |        nan |                2 |               5.16 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.15 |                     2.59 |                              3.77 |                0.791 |
