# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.15 |             13.5 |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               10.5 |
| Baseline THETA0                       |     289    |             11.2 |           595 |                6.17 |           9.37 |           3.19 |          0 |              nan |               11.2 |
| Detector R (no tuning)                |     290    |             10.3 |           597 |                6.1  |           8.53 |           2.84 |         22 |              nan |              nan   |
| Static (llm)                          |     160    |             12.1 |           330 |                3.87 |           6.63 |         159    |          0 |              nan |              nan   |
| Library (llm)                         |     308    |             10.8 |           635 |                5.64 |           6.32 |           3.68 |          4 |              nan |              nan   |
| Library, true condition (llm)         |     329    |             10.8 |           679 |                5.71 |           7.14 |           4.09 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     270    |             12   |           557 |                5.57 |           6.24 |           4.35 |          6 |              nan |              nan   |
| Library + online update (llm)         |     306    |             10.6 |           631 |                5.63 |           6.25 |           3.64 |        nan |                1 |               12.7 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             9.03 |                     11.2 |                             12.9  |                 7.54 |       nan |
| Initialization mode (llm) |             9.47 |                     12.7 |                              6.85 |                 7.11 |         6 |
