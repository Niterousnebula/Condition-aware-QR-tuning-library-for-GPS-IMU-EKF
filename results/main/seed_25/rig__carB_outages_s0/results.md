# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      70.9  |            10.7  |         215   |                8.23 |          10.3  |          7.95  |          0 |              nan |             nan    |
| Library (gwo)                         |      36.4  |            11.6  |         109   |                3.44 |           7.27 |          1.04  |          5 |              nan |             nan    |
| Library, true condition (gwo)         |      33.3  |            12    |          99.5 |                3.44 |           7.08 |          1.1   |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      75.7  |            12    |         231   |                3.48 |           6.69 |          2.61  |          4 |              nan |             nan    |
| Static (bo)                           |      60.5  |            13    |         184   |                3.92 |           6.85 |         18.4   |          0 |              nan |             nan    |
| Library (bo)                          |      34.2  |            10.9  |         101   |                6.35 |           8.69 |          1.98  |          5 |              nan |             nan    |
| Library, true condition (bo)          |      77.3  |            11.5  |         235   |                7.15 |           9.21 |          2.95  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |     122    |            13.9  |         371   |                6.53 |           8.24 |          3.89  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      36    |            10.5  |         108   |                3.44 |           7.62 |          0.959 |        nan |                2 |               7.31 |
| Library + online update (bo)          |      19.8  |            10.9  |          54.5 |                6.21 |           9.32 |          1.93  |        nan |                2 |               9.22 |
| Raw GPS                               |       7.55 |            16    |         nan   |                2.56 |           5.74 |        nan     |        nan |              nan |               5.81 |
| Baseline THETA0                       |      61.6  |            12.6  |         187   |                4    |           6.96 |          1.19  |          0 |              nan |               6.13 |
| Detector R (no tuning)                |      65.8  |            10.4  |         200   |                3.98 |           7.02 |          0.807 |         35 |              nan |             nan    |
| Static (llm)                          |      65.8  |            13.5  |         200   |                3.58 |           6.65 |        104     |          0 |              nan |             nan    |
| Library (llm)                         |     110    |            10.8  |         336   |                4.02 |           7.87 |          5.03  |          5 |              nan |             nan    |
| Library, true condition (llm)         |     111    |            11.3  |         340   |                4.02 |           7.95 |          5.78  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     107    |            11    |         328   |                4.02 |           7.02 |          7.69  |          4 |              nan |             nan    |
| Library + online update (llm)         |     107    |             9.78 |         325   |                4.03 |           7.93 |          4.37  |        nan |                2 |               6.86 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.13 |                              8.02 |                 7.22 |
