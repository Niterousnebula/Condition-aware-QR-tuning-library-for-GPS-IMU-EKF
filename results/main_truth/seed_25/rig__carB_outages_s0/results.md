# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       91.1 |            11.8  |    278        |                5.96 |           8.35 |          5.97  |          0 |              nan |             nan    |
| Library (gwo)                         |       40   |            12.1  |    120        |                3.45 |           7.08 |          0.885 |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       32.3 |            12.3  |     96.3      |                3.46 |           7.04 |          0.988 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       67.2 |            13.3  |    204        |                3.52 |           6.87 |          2.06  |          4 |              nan |             nan    |
| Static (bo)                           |       58.1 |            13.1  |    176        |                3.87 |           6.8  |         19.9   |          0 |              nan |             nan    |
| Library (bo)                          |       60.3 |            10.2  |    183        |                4.8  |           8.17 |          0.961 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       52.9 |             9.63 |    160        |                4.78 |           7.92 |          1.38  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       62.4 |            14.3  |    189        |                4.86 |           7.6  |          3.2   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       31.1 |            11.8  |     92        |                3.47 |           8.13 |          0.935 |        nan |                2 |               6.64 |
| Library + online update (bo)          |       59.7 |            10.2  |    181        |                4.78 |          10.2  |          1.02  |        nan |                2 |              10.5  |
| Raw GPS                               |       93.9 |            16    |    287        |                2.56 |           5.74 |        nan     |        nan |              nan |               5.81 |
| Baseline THETA0                       |       61.6 |            12.6  |    187        |                4    |           6.96 |          1.19  |          0 |              nan |               6.13 |
| Sage-Husa (adaptive R)                |      415   |            13.6  |      1.26e+03 |              141    |          47.5  |          1.12  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       65.8 |            10.4  |    200        |                3.98 |           7.02 |          0.807 |         35 |              nan |             nan    |
| Static (llm)                          |       19.8 |            12.9  |     56.4      |                4.03 |           6.97 |         58.8   |          0 |              nan |             nan    |
| Library (llm)                         |       93.3 |            11.6  |    284        |                3.22 |           8.14 |          6.82  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      105   |            12.3  |    319        |                3.23 |           8.86 |          7.82  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      140   |            12    |    429        |                3.29 |           6.76 |         24.1   |          4 |              nan |             nan    |
| Library + online update (llm)         |       81.5 |            10.5  |    248        |                3.27 |           8.44 |          6.06  |        nan |                2 |               8.07 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.13 |                              8.02 |                 7.22 |
