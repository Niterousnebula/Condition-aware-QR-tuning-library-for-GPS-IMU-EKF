# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        5.8 |            10.4  |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |           403 |                5.13 |           7.2  |           3.07 |          0 |              nan |               9.61 |
| Detector R (no tuning)                |      158   |             9.37 |           464 |                4.96 |           7.48 |           2.77 |         39 |              nan |             nan    |
| Static (llm)                          |      111   |            17.8  |           314 |               58.4  |          29    |           8.78 |          0 |              nan |             nan    |
| Library (llm)                         |       41.4 |            11.2  |           119 |                2.96 |           9.33 |          13    |          8 |              nan |             nan    |
| Library, true condition (llm)         |       54.9 |             9.01 |           160 |                3    |           9.14 |          13.2  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       35.9 |            11.1  |           103 |                2.97 |           7.57 |          28    |          6 |              nan |             nan    |
| Library + online update (llm)         |       41.6 |            11.7  |           120 |                2.96 |           9.6  |          13    |        nan |                1 |               9.77 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.61 |                              8.09 |                 10.1 |
