# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.19 |             14.5 |         nan   |                3.93 |           4.2  |         nan    |        nan |              nan |               7.76 |
| Baseline THETA0                       |     177    |             11.3 |         522   |                4.74 |           7.2  |           3.7  |          0 |              nan |               8.77 |
| Detector R (no tuning)                |     174    |             10.6 |         512   |                4.78 |           7.72 |           2.77 |         46 |              nan |             nan    |
| Static (llm)                          |      61.2  |             11.2 |         179   |                2.87 |           7.61 |          88.5  |          0 |              nan |             nan    |
| Library (llm)                         |      29.1  |             13.7 |          82.6 |                2.93 |           6.95 |           5.91 |          3 |              nan |             nan    |
| Library, true condition (llm)         |      75.4  |             12.1 |         221   |                3.04 |           6.85 |           5.84 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     116    |             10.9 |         342   |                3.24 |           5.22 |          21.8  |          4 |              nan |             nan    |
| Library + online update (llm)         |      50.3  |             14.2 |         146   |                2.96 |           7.41 |           5.63 |        nan |                2 |               7.09 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.74 |                     8.77 |                              8.18 |                 10.1 |
