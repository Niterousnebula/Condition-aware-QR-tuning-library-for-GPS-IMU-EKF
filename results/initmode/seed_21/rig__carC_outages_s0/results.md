# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.34 |            14.1  |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               11.3 |
| Baseline THETA0                       |     293    |             9.43 |           603 |                5.8  |           9.19 |           3.2  |          0 |              nan |               12.5 |
| Detector R (no tuning)                |     293    |             9.19 |           604 |                5.76 |           8.27 |           2.7  |         30 |              nan |              nan   |
| Static (llm)                          |     249    |            11.7  |           514 |                3.67 |           8.02 |           7.35 |          0 |              nan |              nan   |
| Library (llm)                         |     227    |             9.34 |           468 |                5.16 |           7.08 |          12.6  |          3 |              nan |              nan   |
| Library, true condition (llm)         |     271    |            10.8  |           558 |                5.14 |           8.52 |          14    |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     184    |             9.51 |           380 |                5.15 |           5.93 |          38    |          4 |              nan |              nan   |
| Library + online update (llm)         |     226    |             8.26 |           466 |                5.16 |           6.86 |          12.5  |        nan |                2 |               12.4 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             9.61 |                     12.5 |                             15.3  |                 7.54 |       nan |
| Initialization mode (llm) |            10.3  |                     12.4 |                              6.96 |                 8.89 |         6 |
