# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.05 |             16.8 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.06 |
| Baseline THETA0                       |     151    |             10.7 |           445 |                5.07 |           7.12 |           3.56 |          0 |              nan |               8.99 |
| Detector R (no tuning)                |     162    |             13.8 |           477 |                4.93 |           7.26 |           2.83 |         38 |              nan |             nan    |
| Static (llm)                          |     141    |             11.9 |           415 |                2.94 |           5.07 |         113    |          0 |              nan |             nan    |
| Library (llm)                         |     109    |             14.1 |           321 |                3.03 |           9.11 |          26.1  |          6 |              nan |             nan    |
| Library, true condition (llm)         |      77.1  |             15.1 |           226 |                2.95 |           8.88 |          23.3  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     126    |             15.9 |           372 |                2.93 |           6.26 |          72.3  |          6 |              nan |             nan    |
| Library + online update (llm)         |     110    |             13.7 |           323 |                3.03 |           9.05 |          26    |        nan |                2 |               5.61 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.79 |                     8.99 |                              7.87 |                 10.1 |
