# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.33 |            15    |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.55 |
| Baseline THETA0                       |       2.39 |             7.31 |          2.27 |               0.891 |           1.31 |          7.78  |          0 |              nan |               3.27 |
| Detector R (no tuning)                |       2.02 |             5.76 |          2.25 |               0.891 |           1.26 |          0.666 |         67 |              nan |             nan    |
| Static (llm)                          |       2.42 |             7.52 |          1.87 |               0.94  |           1.34 |          3.58  |          0 |              nan |             nan    |
| Library (llm)                         |       2.16 |             6.42 |          2.44 |               0.887 |           1.21 |          0.682 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       2.18 |             6.55 |          2.45 |               0.887 |           1.2  |          0.693 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      12.7  |            46.6  |          4.77 |               0.883 |           1.62 |        312     |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.82 |             4.77 |          2.42 |               0.887 |           1.23 |          0.574 |        nan |                2 |               3.33 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             1.37 |                     3.27 |                              1.69 |                0.845 |       nan |
| Initialization mode (llm) |             1.36 |                     3.33 |                              1.33 |                0.803 |         7 |
