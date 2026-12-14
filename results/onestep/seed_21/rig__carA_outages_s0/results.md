# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.19 |             14.5 |           nan |                3.93 |           4.2  |        nan     |        nan |              nan |               7.76 |
| Baseline THETA0                       |     177    |             11.3 |           522 |                4.74 |           7.2  |          3.7   |          0 |              nan |               8.77 |
| Detector R (no tuning)                |     174    |             10.6 |           512 |                4.78 |           7.72 |          2.77  |         46 |              nan |             nan    |
| Static (llm)                          |     128    |             21.1 |           377 |                6.09 |           5.15 |         65.2   |          0 |              nan |             nan    |
| Library (llm)                         |      72    |             11.4 |           211 |                3.07 |           5.01 |          0.66  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      75.4  |             10.4 |           222 |                3.08 |           4.95 |          0.721 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      97.9  |             13.4 |           288 |                3.21 |           4.76 |          3.34  |          4 |              nan |             nan    |
| Library + online update (llm)         |      70.3  |             11.5 |           206 |                3.06 |           5.75 |          0.454 |        nan |                2 |               7.13 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.74 |                     8.77 |                              8.18 |                 10.1 |
