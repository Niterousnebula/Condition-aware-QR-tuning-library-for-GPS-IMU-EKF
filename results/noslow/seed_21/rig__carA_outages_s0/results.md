# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.19 |             14.5 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               7.76 |
| Baseline THETA0                       |     177    |             11.3 |           522 |                4.74 |           7.2  |           3.7  |          0 |              nan |               8.77 |
| Detector R (no tuning)                |     174    |             10.6 |           512 |                4.78 |           7.72 |           2.77 |         46 |              nan |             nan    |
| Static (llm)                          |      93.2  |             12.1 |           274 |                3.23 |           4.83 |          14.1  |          0 |              nan |             nan    |
| Library (llm)                         |      81.5  |             12   |           239 |                3.15 |           5.62 |           1.33 |          3 |              nan |             nan    |
| Library, true condition (llm)         |      85.2  |             10.7 |           250 |                3.16 |           5.55 |           1.4  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     130    |             14.1 |           382 |                3.15 |           5.06 |          15.9  |          4 |              nan |             nan    |
| Library + online update (llm)         |      80.6  |             12.6 |           237 |                3.15 |           6.3  |           1.09 |        nan |                2 |               7.08 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.74 |                     8.77 |                              8.18 |                 10.1 |
