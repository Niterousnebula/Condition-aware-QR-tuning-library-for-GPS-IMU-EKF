# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        5.8 |            10.4  |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |           403 |                5.13 |           7.2  |           3.07 |          0 |              nan |               9.61 |
| Detector R (no tuning)                |      158   |             9.37 |           464 |                4.96 |           7.48 |           2.77 |         39 |              nan |             nan    |
| Static (llm)                          |      152   |            11.1  |           448 |                4.19 |           8.39 |           4.19 |          0 |              nan |             nan    |
| Library (llm)                         |       89.7 |             9.65 |           263 |                2.88 |           9.85 |           1.2  |          8 |              nan |             nan    |
| Library, true condition (llm)         |       75.7 |             7.75 |           222 |                3.09 |           9.92 |           1.12 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       87   |             9.39 |           255 |                2.88 |           9.77 |           1.5  |          6 |              nan |             nan    |
| Library + online update (llm)         |       86   |            10.1  |           252 |                2.91 |          10.1  |           1.19 |        nan |                1 |               7.57 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             9.95 |                     9.61 |                              8.09 |                 10.1 |       nan |
| Initialization mode (llm) |            10.4  |                     7.57 |                              5.4  |                 11.2 |         6 |
