# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.19 |             14.5 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               7.76 |
| Baseline THETA0                       |     177    |             11.3 |           522 |                4.74 |           7.2  |           3.7  |          0 |              nan |               8.77 |
| Detector R (no tuning)                |     174    |             10.6 |           512 |                4.78 |           7.72 |           2.77 |         46 |              nan |             nan    |
| Static (llm)                          |     100    |             11.7 |           295 |                3.23 |           4.9  |          34.6  |          0 |              nan |             nan    |
| Library (llm)                         |     182    |             12.1 |           537 |                3.04 |           5.73 |           2.24 |          3 |              nan |             nan    |
| Library, true condition (llm)         |     178    |             11.2 |           523 |                2.98 |           5.84 |           2.48 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      98.4  |             23.6 |           288 |                3.6  |           5.19 |          35.2  |          4 |              nan |             nan    |
| Library + online update (llm)         |     143    |             12.3 |           422 |                2.94 |           6.4  |           2.25 |        nan |                2 |               7.88 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             9.74 |                     8.77 |                              8.18 |                 10.1 |       nan |
| Initialization mode (llm) |             9.59 |                     7.88 |                              9.61 |                 10.1 |         7 |
