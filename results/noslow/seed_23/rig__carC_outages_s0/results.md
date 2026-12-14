# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        8.9 |            18.4  |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               10.1 |
| Baseline THETA0                       |      289   |            11.9  |           596 |                6.17 |           9.48 |           3.76 |          0 |              nan |               10.5 |
| Detector R (no tuning)                |      290   |            10.1  |           599 |                6    |           8.12 |           2.68 |         26 |              nan |              nan   |
| Static (llm)                          |      132   |             7.28 |           272 |                6.64 |           7.54 |          13.1  |          0 |              nan |              nan   |
| Library (llm)                         |      160   |            12.6  |           330 |                6.28 |           7.64 |          13.7  |          3 |              nan |              nan   |
| Library, true condition (llm)         |      181   |            12.2  |           373 |                6.3  |           8.89 |          15    |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      139   |             8.62 |           286 |                6.12 |           7.11 |          20.8  |          3 |              nan |              nan   |
| Library + online update (llm)         |      160   |            14.8  |           329 |                6.26 |           8.01 |          13.5  |        nan |                2 |               10   |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.71 |                     10.5 |                              14.6 |                 7.53 |
