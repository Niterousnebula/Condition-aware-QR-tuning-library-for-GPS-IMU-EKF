# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.15 |             13.5 |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               10.5 |
| Baseline THETA0                       |     289    |             11.2 |           595 |                6.17 |           9.37 |           3.19 |          0 |              nan |               11.2 |
| Detector R (no tuning)                |     290    |             10.3 |           597 |                6.1  |           8.53 |           2.84 |         22 |              nan |              nan   |
| Static (llm)                          |     178    |             13.3 |           368 |                3.58 |           6.54 |          43.5  |          0 |              nan |              nan   |
| Library (llm)                         |     184    |             12.8 |           379 |                6.49 |           8.84 |          16.3  |          4 |              nan |              nan   |
| Library, true condition (llm)         |     206    |             18.7 |           425 |                6.87 |           9.49 |          16    |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     181    |              6   |           373 |                6.45 |           8.82 |          17.2  |          6 |              nan |              nan   |
| Library + online update (llm)         |     184    |             13.3 |           380 |                6.49 |           8.64 |          16.3  |        nan |                1 |               14.8 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.03 |                     11.2 |                              12.9 |                 7.54 |
