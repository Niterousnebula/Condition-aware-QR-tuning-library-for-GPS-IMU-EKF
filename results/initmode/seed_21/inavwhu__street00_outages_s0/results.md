# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.63 |            12.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.2  |
| Baseline THETA0                       |       1.95 |             5.42 |          2.27 |               0.892 |           1.24 |          5.85  |          0 |              nan |               2.59 |
| Detector R (no tuning)                |       1.9  |             5.23 |          2.25 |               0.891 |           1.22 |          0.512 |         63 |              nan |             nan    |
| Static (llm)                          |       1.96 |             5.39 |          1.86 |               1.01  |           1.33 |          3.99  |          0 |              nan |             nan    |
| Library (llm)                         |       1.74 |             4.41 |          2.13 |               0.887 |           1.24 |          0.462 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.72 |             4.4  |          2.13 |               0.887 |           1.21 |          0.446 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      11.6  |            41.8  |          2.13 |               0.888 |           2.97 |         81.5   |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.61 |             3.77 |          2.13 |               0.887 |           1.22 |          0.372 |        nan |                2 |               2.57 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             1.15 |                     2.59 |                              3.77 |                0.791 |       nan |
| Initialization mode (llm) |             1.14 |                     2.57 |                              1.85 |                0.777 |         8 |
