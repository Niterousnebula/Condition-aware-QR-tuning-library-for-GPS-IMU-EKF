# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.34 |            14.1  |         nan   |                2.67 |           5.23 |         nan    |        nan |              nan |               11.3 |
| Baseline THETA0                       |     293    |             9.43 |         603   |                5.8  |           9.19 |           3.2  |          0 |              nan |               12.5 |
| Detector R (no tuning)                |     293    |             9.19 |         604   |                5.76 |           8.27 |           2.7  |         30 |              nan |              nan   |
| Static (llm)                          |     205    |            13.7  |         423   |                4.85 |           7.08 |          23.8  |          0 |              nan |              nan   |
| Library (llm)                         |      47.3  |             9.62 |          96.8 |                3.25 |           6.64 |           2.15 |          3 |              nan |              nan   |
| Library, true condition (llm)         |     151    |            10.2  |         312   |                3.23 |           6.51 |           2.13 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      78.4  |            35.6  |         159   |                3.47 |           5.34 |          60    |          4 |              nan |              nan   |
| Library + online update (llm)         |      47.4  |             9.46 |          96.9 |                3.25 |           6.61 |           2.14 |        nan |                2 |               11.2 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.61 |                     12.5 |                              15.3 |                 7.54 |
