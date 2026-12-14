# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.15 |            13.5  |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               10.5 |
| Baseline THETA0                       |     289    |            11.2  |           595 |                6.17 |           9.37 |           3.19 |          0 |              nan |               11.2 |
| Detector R (no tuning)                |     290    |            10.3  |           597 |                6.1  |           8.53 |           2.84 |         22 |              nan |              nan   |
| Static (llm)                          |     110    |             7.06 |           226 |                5.97 |           7.44 |          11.1  |          0 |              nan |              nan   |
| Library (llm)                         |     350    |            10.7  |           722 |                6.82 |           8.05 |          10.6  |          4 |              nan |              nan   |
| Library, true condition (llm)         |     238    |            12.5  |           491 |                6.69 |           9.35 |           9.98 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     362    |             7.76 |           747 |                6.8  |           8    |          11.4  |          6 |              nan |              nan   |
| Library + online update (llm)         |     349    |            10.5  |           720 |                6.82 |           7.89 |          10.8  |        nan |                1 |               10.9 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.03 |                     11.2 |                              12.9 |                 7.54 |
