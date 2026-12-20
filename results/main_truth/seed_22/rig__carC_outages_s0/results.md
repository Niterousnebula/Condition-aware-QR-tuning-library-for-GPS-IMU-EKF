# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       82.1 |             6.64 |           169 |                6.16 |           7.73 |          6.69  |          0 |              nan |              nan   |
| Library (gwo)                         |       68.4 |             7.96 |           141 |                5.15 |           6.11 |          0.673 |          4 |              nan |              nan   |
| Library, true condition (gwo)         |       74.8 |             8.38 |           154 |                5.17 |           6.57 |          0.649 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |       54.3 |            10.1  |           111 |                5.11 |           6.06 |          0.941 |          6 |              nan |              nan   |
| Static (bo)                           |       65.5 |             6.46 |           134 |                6.11 |           7.52 |          7.82  |          0 |              nan |              nan   |
| Library (bo)                          |      104   |             9.44 |           213 |                5.98 |           6.95 |          0.293 |          4 |              nan |              nan   |
| Library, true condition (bo)          |      125   |             9.84 |           257 |                6.06 |           7.72 |          0.423 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |       85.2 |            10.7  |           175 |                5.93 |           6.92 |          0.347 |          6 |              nan |              nan   |
| Library + online update (gwo)         |       72   |             7.71 |           148 |                5.13 |           5.95 |          0.637 |        nan |                1 |               10.6 |
| Library + online update (bo)          |      108   |             9.27 |           222 |                5.95 |           6.8  |          0.264 |        nan |                1 |               10.3 |
| Raw GPS                               |      138   |            13.2  |           285 |                2.67 |           5.35 |        nan     |        nan |              nan |               10.5 |
| Baseline THETA0                       |      289   |            11.2  |           595 |                6.17 |           9.37 |          3.19  |          0 |              nan |               11.2 |
| Sage-Husa (adaptive R)                |      233   |            18.4  |           472 |               41.8  |          56.9  |          1.1   |          0 |              nan |              nan   |
| Detector R (no tuning)                |      290   |            10.3  |           597 |                6.1  |           8.53 |          2.84  |         22 |              nan |              nan   |
| Static (llm)                          |      119   |             7.71 |           246 |                5.55 |           6.97 |         25.7   |          0 |              nan |              nan   |
| Library (llm)                         |      300   |            14    |           619 |                6.42 |           8.01 |          8.81  |          4 |              nan |              nan   |
| Library, true condition (llm)         |      234   |            16.2  |           482 |                6.31 |           8.83 |          8.86  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      312   |             9.92 |           644 |                6.4  |           7.81 |          9.85  |          6 |              nan |              nan   |
| Library + online update (llm)         |      299   |            13.8  |           617 |                6.42 |           8.05 |          8.78  |        nan |                1 |               11.7 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.03 |                     11.2 |                              12.9 |                 7.54 |
