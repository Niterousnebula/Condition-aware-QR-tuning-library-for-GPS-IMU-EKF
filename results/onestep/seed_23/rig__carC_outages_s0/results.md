# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        8.9 |            18.4  |         nan   |                2.67 |           5.23 |         nan    |        nan |              nan |               10.1 |
| Baseline THETA0                       |      289   |            11.9  |         596   |                6.17 |           9.48 |           3.76 |          0 |              nan |               10.5 |
| Detector R (no tuning)                |      290   |            10.1  |         599   |                6    |           8.12 |           2.68 |         26 |              nan |              nan   |
| Static (llm)                          |      337   |            19    |         694   |                5.71 |           9.65 |          44.4  |          0 |              nan |              nan   |
| Library (llm)                         |       24.2 |             9.23 |          48.3 |                3.88 |           6.84 |           4.78 |          3 |              nan |              nan   |
| Library, true condition (llm)         |      180   |             7.43 |         372   |                3.8  |           7.07 |           5.35 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      138   |            12.6  |         285   |                3.79 |           6.59 |          28.2  |          3 |              nan |              nan   |
| Library + online update (llm)         |       24.8 |            10.3  |          49.7 |                3.87 |           6.49 |           4.51 |        nan |                2 |               11.6 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.71 |                     10.5 |                              14.6 |                 7.53 |
