# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.15 |            13.5  |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               10.5 |
| Baseline THETA0                       |     289    |            11.2  |           595 |                6.17 |           9.37 |           3.19 |          0 |              nan |               11.2 |
| Detector R (no tuning)                |     290    |            10.3  |           597 |                6.1  |           8.53 |           2.84 |         22 |              nan |              nan   |
| Static (llm)                          |      88.4  |             7.39 |           182 |                6.34 |           9.14 |           4.54 |          0 |              nan |              nan   |
| Library (llm)                         |      81.7  |             6.47 |           168 |                5.48 |           6.8  |           1.99 |          4 |              nan |              nan   |
| Library, true condition (llm)         |      82    |             9.23 |           169 |                5.48 |           7.14 |           1.93 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      82.4  |             6.72 |           170 |                5.48 |           6.72 |           2.58 |          6 |              nan |              nan   |
| Library + online update (llm)         |      82    |             6.32 |           169 |                5.48 |           6.59 |           1.95 |        nan |                1 |               12.5 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.03 |                     11.2 |                              12.9 |                 7.54 |
