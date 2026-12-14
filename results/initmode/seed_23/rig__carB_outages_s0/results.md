# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.78 |            16.9  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |      62.7  |             9.78 |           191 |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Detector R (no tuning)                |      70.8  |             7.49 |           216 |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |     110    |             4.89 |           336 |                7.61 |           9.78 |          9.36  |          0 |              nan |             nan    |
| Library (llm)                         |      82.2  |             5.81 |           250 |                3.27 |           8.32 |          3.78  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      84.8  |             6.46 |           258 |                3.33 |           8.53 |          4.48  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     134    |             8.32 |           409 |                3.33 |           7.08 |         19.9   |          4 |              nan |             nan    |
| Library + online update (llm)         |      77.1  |             5    |           235 |                3.27 |           8.5  |          3.63  |        nan |                2 |               7.89 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             7.15 |                     6.82 |                              6.04 |                 7.26 |       nan |
| Initialization mode (llm) |             7.41 |                     7.89 |                              6.83 |                 7.23 |         3 |
