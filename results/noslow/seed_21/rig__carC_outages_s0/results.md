# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.34 |            14.1  |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               11.3 |
| Baseline THETA0                       |     293    |             9.43 |           603 |                5.8  |           9.19 |           3.2  |          0 |              nan |               12.5 |
| Detector R (no tuning)                |     293    |             9.19 |           604 |                5.76 |           8.27 |           2.7  |         30 |              nan |              nan   |
| Static (llm)                          |     228    |             8.61 |           471 |                6.76 |           9.47 |           1    |          0 |              nan |              nan   |
| Library (llm)                         |     286    |             9.94 |           590 |                3.39 |           6.23 |           2.91 |          3 |              nan |              nan   |
| Library, true condition (llm)         |     130    |            10.6  |           268 |                3.36 |           6.53 |           3.34 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     335    |            17.2  |           690 |                3.67 |           5.84 |          76.7  |          4 |              nan |              nan   |
| Library + online update (llm)         |     301    |             8.92 |           622 |                3.41 |           6.05 |           2.91 |        nan |                2 |               11.1 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.61 |                     12.5 |                              15.3 |                 7.54 |
