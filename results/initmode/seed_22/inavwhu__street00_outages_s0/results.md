# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.16 |            14.4  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.37 |
| Baseline THETA0                       |       2.25 |             6.68 |          2.23 |               0.891 |           1.32 |          7.31  |          0 |              nan |               2.35 |
| Detector R (no tuning)                |       2.64 |             8.33 |          2.26 |               0.891 |           1.37 |          0.625 |         66 |              nan |             nan    |
| Static (llm)                          |       2.06 |             6.04 |          1.44 |               1.04  |           1.31 |          3.84  |          0 |              nan |             nan    |
| Library (llm)                         |       1.34 |             1.9  |          1.86 |               0.891 |           1.24 |          0.539 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.32 |             1.89 |          1.87 |               0.891 |           1.21 |          0.529 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      33    |           112    |         11.3  |               0.884 |          14.4  |        265     |          5 |              nan |             nan    |
| Library + online update (llm)         |       1.35 |             2    |          1.87 |               0.891 |           1.24 |          0.488 |        nan |                2 |               1.8  |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |            1.11  |                     2.35 |                              2.21 |                0.818 |       nan |
| Initialization mode (llm) |            0.997 |                     1.8  |                              1.24 |                0.836 |         7 |
