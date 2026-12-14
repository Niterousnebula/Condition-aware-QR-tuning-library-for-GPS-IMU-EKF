# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.34 |            14.1  |           nan |                2.67 |           5.23 |          nan   |        nan |              nan |               11.3 |
| Baseline THETA0                       |     293    |             9.43 |           603 |                5.8  |           9.19 |            3.2 |          0 |              nan |               12.5 |
| Detector R (no tuning)                |     293    |             9.19 |           604 |                5.76 |           8.27 |            2.7 |         30 |              nan |              nan   |
| Static (llm)                          |      96    |            14.7  |           197 |                3.58 |           6.09 |           87.4 |          0 |              nan |              nan   |
| Library (llm)                         |     192    |            10.6  |           395 |                6.77 |           8.15 |           14.5 |          3 |              nan |              nan   |
| Library, true condition (llm)         |     183    |            14.3  |           377 |                6.83 |           9.73 |           14.4 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     193    |            10.8  |           397 |                6.78 |           7.94 |           16.7 |          4 |              nan |              nan   |
| Library + online update (llm)         |     193    |            11    |           397 |                6.75 |           7.84 |           14.3 |        nan |                2 |               10.5 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.61 |                     12.5 |                              15.3 |                 7.54 |
