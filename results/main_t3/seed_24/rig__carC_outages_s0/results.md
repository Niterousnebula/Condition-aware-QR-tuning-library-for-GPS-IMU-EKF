# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |        125 |             7.85 |           258 |                5.67 |           7.04 |          0.978 |          0 |              nan |              nan   |
| Library (gwo)                         |        145 |             8.49 |           299 |                6.33 |           7.37 |          0.473 |          3 |              nan |              nan   |
| Library, true condition (gwo)         |        146 |             7.84 |           302 |                6.32 |           7.91 |          0.483 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |        147 |             7.68 |           303 |                6.34 |           7.35 |          0.527 |          4 |              nan |              nan   |
| Static (bo)                           |        127 |             8.92 |           262 |                6.38 |           8.24 |          0.434 |          0 |              nan |              nan   |
| Library (bo)                          |        108 |             8.88 |           222 |                4.36 |           6.02 |          0.389 |          3 |              nan |              nan   |
| Library, true condition (bo)          |        106 |             7.82 |           217 |                4.36 |           6.13 |          0.401 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |        115 |             9.18 |           237 |                4.38 |           6.01 |          0.677 |          4 |              nan |              nan   |
| Library + online update (gwo)         |        145 |             8.98 |           299 |                6.25 |           7.4  |          0.459 |        nan |                2 |               10.1 |
| Library + online update (bo)          |        108 |             9.22 |           222 |                4.35 |           6.04 |          0.378 |        nan |                2 |               10.3 |
| Raw GPS                               |        138 |            11.4  |           285 |                2.67 |           5.39 |        nan     |        nan |              nan |               10.4 |
| Baseline THETA0                       |        293 |             7.89 |           604 |                5.77 |           9.32 |          3.17  |          0 |              nan |               11.1 |
| Sage-Husa (adaptive R)                |        236 |            13.2  |           481 |               33.7  |          50    |          1.52  |          0 |              nan |              nan   |
| Detector R (no tuning)                |        290 |             8.85 |           599 |                5.8  |           8.97 |          2.93  |         21 |              nan |              nan   |
| Static (llm)                          |        397 |             7.94 |           819 |                5.13 |           6.76 |         83.4   |          0 |              nan |              nan   |
| Library (llm)                         |        329 |            15.7  |           678 |                5.54 |           7.44 |          8.88  |          3 |              nan |              nan   |
| Library, true condition (llm)         |        278 |            10.3  |           573 |                5.56 |           8.12 |          9.7   |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |        314 |             9.45 |           647 |                5.55 |           6.75 |         15.9   |          4 |              nan |              nan   |
| Library + online update (llm)         |        328 |            17.2  |           676 |                5.54 |           7.71 |          8.89  |        nan |                2 |               10.7 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.94 |                     11.1 |                              13.5 |                 7.53 |
