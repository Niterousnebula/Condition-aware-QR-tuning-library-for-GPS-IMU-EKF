# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.05 |             16.8 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.06 |
| Baseline THETA0                       |     151    |             10.7 |           445 |                5.07 |           7.12 |           3.56 |          0 |              nan |               8.99 |
| Detector R (no tuning)                |     162    |             13.8 |           477 |                4.93 |           7.26 |           2.83 |         38 |              nan |             nan    |
| Static (llm)                          |      98.6  |             12.9 |           290 |                2.87 |           5.01 |         102    |          0 |              nan |             nan    |
| Library (llm)                         |     103    |             16.9 |           303 |                2.99 |           9.21 |          24.2  |          6 |              nan |             nan    |
| Library, true condition (llm)         |     101    |             12.5 |           295 |                2.86 |           9.11 |          21.1  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     116    |             18.5 |           339 |                2.98 |           7.47 |          44.1  |          6 |              nan |             nan    |
| Library + online update (llm)         |     110    |             17.9 |           324 |                2.98 |           9.21 |          24    |        nan |                2 |               7.07 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.79 |                     8.99 |                              7.87 |                 10.1 |
