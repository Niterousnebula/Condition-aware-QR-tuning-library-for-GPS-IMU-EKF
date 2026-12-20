# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       61.1 |             8.65 |         179   |                2.96 |           4.98 |          1.23  |          0 |              nan |             nan    |
| Library (gwo)                         |       96.4 |             9.34 |         283   |                2.97 |           7.84 |          0.902 |          8 |              nan |             nan    |
| Library, true condition (gwo)         |       77   |             8.78 |         226   |                2.91 |           7.76 |          0.955 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       97.7 |             9.18 |         287   |                2.95 |           7.83 |          1.2   |          6 |              nan |             nan    |
| Static (bo)                           |       33.1 |             9.86 |          95.4 |                2.82 |           7.42 |        215     |          0 |              nan |             nan    |
| Library (bo)                          |      112   |            10.2  |         328   |                2.83 |          10.8  |          0.995 |          8 |              nan |             nan    |
| Library, true condition (bo)          |       98.5 |             8.54 |         289   |                2.83 |          11.3  |          1.03  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      101   |            10    |         296   |                2.83 |          10.7  |          1.28  |          6 |              nan |             nan    |
| Library + online update (gwo)         |       97.1 |            10.1  |         285   |                2.99 |           8.18 |          0.861 |        nan |                1 |               7.78 |
| Library + online update (bo)          |      111   |            10.7  |         325   |                2.95 |          10.5  |          0.943 |        nan |                1 |               7.71 |
| Raw GPS                               |      131   |            10.3  |         385   |                3.93 |           4.26 |        nan     |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |         403   |                5.13 |           7.2  |          3.07  |          0 |              nan |               9.61 |
| Sage-Husa (adaptive R)                |      185   |            20.1  |         535   |               72    |          30.6  |          0.344 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      158   |             9.37 |         464   |                4.96 |           7.48 |          2.77  |         39 |              nan |             nan    |
| Static (llm)                          |       95   |             8.05 |         280   |                3.1  |           6.41 |          3.67  |          0 |              nan |             nan    |
| Library (llm)                         |       48.8 |            12    |         142   |                2.96 |           9.3  |          9.04  |          8 |              nan |             nan    |
| Library, true condition (llm)         |       63.6 |             8.62 |         186   |                2.98 |           8.54 |          8.45  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       66.3 |            13    |         194   |                3.03 |           8.59 |         12.9   |          6 |              nan |             nan    |
| Library + online update (llm)         |       50.4 |            12.6  |         146   |                2.96 |           9.81 |          9.02  |        nan |                1 |               8.51 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.61 |                              8.09 |                 10.1 |
