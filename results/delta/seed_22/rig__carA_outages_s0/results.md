# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.05 |             16.8 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.06 |
| Baseline THETA0                       |     151    |             10.7 |           445 |                5.07 |           7.12 |           3.56 |          0 |              nan |               8.99 |
| Detector R (no tuning)                |     162    |             13.8 |           477 |                4.93 |           7.26 |           2.83 |         38 |              nan |             nan    |
| Static (llm)                          |     104    |             10.4 |           305 |                2.92 |           5.73 |          54.4  |          0 |              nan |             nan    |
| Library (llm)                         |     113    |             20   |           331 |                2.95 |           8.59 |          16.7  |          6 |              nan |             nan    |
| Library, true condition (llm)         |     115    |             12.9 |           339 |                2.83 |           8.34 |          13.9  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     121    |             23.4 |           355 |                2.93 |           7.02 |          30.9  |          6 |              nan |             nan    |
| Library + online update (llm)         |     109    |             21.3 |           321 |                2.95 |           8.57 |          16.6  |        nan |                2 |               6.98 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.79 |                     8.99 |                              7.87 |                 10.1 |
