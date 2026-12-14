# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.05 |             16.8 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.06 |
| Baseline THETA0                       |     151    |             10.7 |           445 |                5.07 |           7.12 |           3.56 |          0 |              nan |               8.99 |
| Detector R (no tuning)                |     162    |             13.8 |           477 |                4.93 |           7.26 |           2.83 |         38 |              nan |             nan    |
| Static (llm)                          |      39.1  |             11   |           113 |                2.89 |           7.07 |         111    |          0 |              nan |             nan    |
| Library (llm)                         |     128    |             14.5 |           376 |                3.01 |           8.9  |          24.6  |          6 |              nan |             nan    |
| Library, true condition (llm)         |      40.4  |             15.4 |           116 |                2.92 |           8.58 |          22.2  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     122    |             15.5 |           358 |                2.98 |           7.15 |          41.7  |          6 |              nan |             nan    |
| Library + online update (llm)         |     126    |             14.2 |           370 |                3    |           8.81 |          24.2  |        nan |                2 |               6.03 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.79 |                     8.99 |                              7.87 |                 10.1 |
