# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.34 |            14.1  |         nan   |                2.67 |           5.23 |        nan     |        nan |              nan |               11.3 |
| Baseline THETA0                       |     293    |             9.43 |         603   |                5.8  |           9.19 |          3.2   |          0 |              nan |               12.5 |
| Detector R (no tuning)                |     293    |             9.19 |         604   |                5.76 |           8.27 |          2.7   |         30 |              nan |              nan   |
| Static (llm)                          |     105    |            13.8  |         216   |                3.81 |           6.05 |         23.5   |          0 |              nan |              nan   |
| Library (llm)                         |      42.1  |            10.4  |          85.9 |                3.77 |           6.37 |          1.08  |          3 |              nan |              nan   |
| Library, true condition (llm)         |     108    |            10.1  |         223   |                3.75 |           6.03 |          1.16  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      51.5  |            11.8  |         106   |                3.81 |           6.21 |          8.5   |          4 |              nan |              nan   |
| Library + online update (llm)         |      77.8  |             9.34 |         160   |                3.8  |           6.09 |          0.992 |        nan |                2 |               11.3 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.61 |                     12.5 |                              15.3 |                 7.54 |
