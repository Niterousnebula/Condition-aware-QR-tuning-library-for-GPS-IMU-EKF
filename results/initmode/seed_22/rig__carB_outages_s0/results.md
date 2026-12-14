# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.31 |            15.1  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |      70.6  |            10.1  |           215 |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Detector R (no tuning)                |      67.4  |             9.43 |           205 |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |      67.7  |            10.5  |           203 |               10.2  |          14.2  |          5.31  |          0 |              nan |             nan    |
| Library (llm)                         |      95.2  |             7.77 |           290 |                3.45 |           7.18 |          1.06  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      72.6  |             8.21 |           221 |                3.53 |           6.88 |          1.04  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     159    |             8.62 |           487 |                3.5  |           6.69 |          2.05  |          4 |              nan |             nan    |
| Library + online update (llm)         |      90.3  |             8.05 |           275 |                3.47 |           7.15 |          0.97  |        nan |                2 |               6.49 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             6.95 |                     6.39 |                              7.29 |                 7.14 |       nan |
| Initialization mode (llm) |             7.03 |                     6.49 |                              6.21 |                 7.21 |         3 |
