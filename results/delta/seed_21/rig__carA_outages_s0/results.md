# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.19 |             14.5 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               7.76 |
| Baseline THETA0                       |     177    |             11.3 |           522 |                4.74 |           7.2  |           3.7  |          0 |              nan |               8.77 |
| Detector R (no tuning)                |     174    |             10.6 |           512 |                4.78 |           7.72 |           2.77 |         46 |              nan |             nan    |
| Static (llm)                          |      83    |             11.4 |           244 |                3.2  |           4.96 |          29.4  |          0 |              nan |             nan    |
| Library (llm)                         |      68.2  |             12.2 |           200 |                3.14 |           5.81 |           1.71 |          3 |              nan |             nan    |
| Library, true condition (llm)         |      73.4  |             10.8 |           215 |                3.15 |           5.73 |           1.79 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     122    |             13.5 |           359 |                3.13 |           5.03 |          21.7  |          4 |              nan |             nan    |
| Library + online update (llm)         |      68.7  |             12.9 |           201 |                3.13 |           6.46 |           1.47 |        nan |                2 |               7.03 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.74 |                     8.77 |                              8.18 |                 10.1 |
