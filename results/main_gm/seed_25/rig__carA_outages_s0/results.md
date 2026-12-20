# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      101   |             9.7  |           296 |                3.13 |           6.06 |          1.16  |          0 |              nan |             nan    |
| Library (gwo)                         |       52.9 |            18.2  |           152 |                2.75 |          10.4  |         86.7   |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       54.3 |            25.8  |           155 |                2.69 |          10.1  |         65.6   |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       53.3 |            20.6  |           153 |                2.76 |           9.62 |         97.6   |          4 |              nan |             nan    |
| Static (bo)                           |      102   |            10.2  |           299 |                2.9  |           5.14 |         14.9   |          0 |              nan |             nan    |
| Library (bo)                          |      101   |            10.5  |           298 |                3.16 |           5.27 |          0.633 |          2 |              nan |             nan    |
| Library, true condition (bo)          |       98   |             9.51 |           288 |                3.14 |           5.14 |          0.537 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       92.4 |            11.4  |           272 |                3.12 |           4.79 |          0.955 |          4 |              nan |             nan    |
| Library + online update (gwo)         |       52.8 |            17.8  |           152 |                2.76 |          10.4  |         86.5   |        nan |                2 |              10.6  |
| Library + online update (bo)          |      102   |            10.4  |           299 |                3.17 |           5.23 |          0.657 |        nan |                2 |               9.27 |
| Raw GPS                               |      131   |            10.8  |           385 |                3.93 |           4.29 |        nan     |        nan |              nan |               9.13 |
| Baseline THETA0                       |      162   |            10.5  |           478 |                4.97 |           7.41 |          2.85  |          0 |              nan |              11.3  |
| Sage-Husa (adaptive R)                |      184   |            19.9  |           533 |               70.5  |          30.7  |          0.337 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      163   |            10.5  |           480 |                4.96 |           7.41 |          2.84  |         12 |              nan |             nan    |
| Static (llm)                          |       94.5 |            17    |           275 |                5.49 |          15.9  |         31.2   |          0 |              nan |             nan    |
| Library (llm)                         |       96.6 |            12.8  |           283 |                2.76 |          11.2  |          0.823 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       81   |            11.8  |           237 |                2.84 |          11.4  |          0.55  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       99.5 |            13.9  |           291 |                2.74 |          11.3  |          0.845 |          4 |              nan |             nan    |
| Library + online update (llm)         |      102   |            12.8  |           300 |                2.71 |          11    |          0.815 |        nan |                2 |              10.9  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             10.4 |                     11.3 |                              7.97 |                 10.1 |
