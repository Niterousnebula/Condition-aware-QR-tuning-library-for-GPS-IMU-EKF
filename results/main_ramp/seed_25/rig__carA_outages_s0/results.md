# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       62.4 |             13.2 |           183 |                3    |           5.52 |          1.46  |          0 |              nan |              nan   |
| Library (gwo)                         |       51.9 |             17.3 |           150 |                2.94 |          10.9  |         63.3   |          2 |              nan |              nan   |
| Library, true condition (gwo)         |       70.9 |             21.4 |           206 |                2.91 |           9.24 |         29.5   |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |       46.1 |             15.1 |           133 |                2.96 |           7.66 |         85.8   |          2 |              nan |              nan   |
| Static (bo)                           |       96.7 |             13.3 |           284 |                2.94 |           5.83 |          2.33  |          0 |              nan |              nan   |
| Library (bo)                          |       64.4 |             13.3 |           189 |                3.21 |           5.56 |          0.863 |          2 |              nan |              nan   |
| Library, true condition (bo)          |       71.9 |             13.6 |           211 |                3.2  |           5.11 |          0.628 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |       49.1 |             13.7 |           143 |                3.26 |           5.24 |          2.59  |          2 |              nan |              nan   |
| Library + online update (gwo)         |       51.9 |             17.3 |           150 |                2.96 |          10.9  |         63.6   |        nan |                1 |               10.2 |
| Library + online update (bo)          |       64.4 |             13.3 |           189 |                3.21 |           5.56 |          0.883 |        nan |                1 |               11.1 |
| Raw GPS                               |      131   |             13.6 |           385 |                3.93 |           4.42 |        nan     |        nan |              nan |               11.1 |
| Baseline THETA0                       |      148   |             12.5 |           437 |                4.98 |           7.01 |          2.61  |          0 |              nan |               12.7 |
| Sage-Husa (adaptive R)                |      184   |             29.7 |           533 |               70.1  |          30.8  |          0.336 |          0 |              nan |              nan   |
| Detector R (no tuning)                |      148   |             12.5 |           437 |                4.98 |           7.01 |          2.61  |          0 |              nan |              nan   |
| Static (llm)                          |       82.1 |             22.7 |           237 |                3.52 |          16.8  |         39.6   |          0 |              nan |              nan   |
| Library (llm)                         |       77.4 |             23.8 |           224 |                2.87 |          14.9  |          1.62  |          2 |              nan |              nan   |
| Library, true condition (llm)         |       98.3 |             17   |           288 |                2.82 |          11    |          0.686 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |       78.2 |             23.8 |           226 |                2.87 |          16.5  |          1.69  |          2 |              nan |              nan   |
| Library + online update (llm)         |       77.4 |             23.8 |           224 |                2.87 |          14.8  |          1.61  |        nan |                1 |               10.3 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             10.9 |                     12.7 |                              6.99 |                 10.2 |
