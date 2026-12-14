# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.15 |            13.5  |         nan   |                2.67 |           5.23 |        nan     |        nan |              nan |               10.5 |
| Baseline THETA0                       |     289    |            11.2  |         595   |                6.17 |           9.37 |          3.19  |          0 |              nan |               11.2 |
| Detector R (no tuning)                |     290    |            10.3  |         597   |                6.1  |           8.53 |          2.84  |         22 |              nan |              nan   |
| Static (llm)                          |     177    |            13.6  |         365   |                3.35 |           6.43 |        160     |          0 |              nan |              nan   |
| Library (llm)                         |     167    |             8.67 |         343   |                3.03 |           6.06 |          0.698 |          4 |              nan |              nan   |
| Library, true condition (llm)         |     162    |             9.62 |         333   |                3.03 |           5.66 |          0.694 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      28.1  |            31.7  |          51.7 |                3.42 |           5.74 |         18.8   |          6 |              nan |              nan   |
| Library + online update (llm)         |     167    |             8.4  |         344   |                3.03 |           5.89 |          0.672 |        nan |                1 |               10.4 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.03 |                     11.2 |                              12.9 |                 7.54 |
