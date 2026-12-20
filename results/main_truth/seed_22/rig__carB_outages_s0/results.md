# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       25.5 |             8.3  |     74.6      |                5.65 |           7.93 |          1.43  |          0 |              nan |             nan    |
| Library (gwo)                         |       98.5 |             8.58 |    300        |                6.62 |           8.48 |          2.28  |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       95.5 |             8.98 |    291        |                6.61 |           9.47 |          3.32  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      109   |             8.8  |    334        |                6.62 |           8.26 |          3.57  |          4 |              nan |             nan    |
| Static (bo)                           |      101   |            11.6  |    308        |                3.2  |           6.44 |        195     |          0 |              nan |             nan    |
| Library (bo)                          |       47.2 |             9.5  |    143        |                4.62 |           7.2  |          0.856 |          5 |              nan |             nan    |
| Library, true condition (bo)          |       38.8 |            10.1  |    117        |                4.61 |           7.56 |          1.13  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       28.2 |            10.6  |     83.5      |                4.55 |           7.03 |          5.29  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       93.9 |             7.91 |    286        |                6.77 |           8.63 |          2.17  |        nan |                2 |               7.55 |
| Library + online update (bo)          |       50.1 |             8.56 |    152        |                4.69 |           7.58 |          0.855 |        nan |                2 |               6.51 |
| Raw GPS                               |       93.9 |            14    |    287        |                2.56 |           6.15 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |       70.6 |            10.1  |    215        |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Sage-Husa (adaptive R)                |      395   |            13.8  |      1.19e+03 |              146    |          46.5  |          1.11  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       67.4 |             9.43 |    205        |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |       77.9 |             7.94 |    237        |                6.24 |           8.62 |         12     |          0 |              nan |             nan    |
| Library (llm)                         |       44.4 |             8.86 |    134        |                3.53 |           6.97 |          0.856 |          5 |              nan |             nan    |
| Library, true condition (llm)         |       31.6 |             9.04 |     94.6      |                3.56 |           6.94 |          0.971 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       56.4 |             9.63 |    171        |                3.51 |           6.56 |          1.55  |          4 |              nan |             nan    |
| Library + online update (llm)         |       42   |             8.38 |    127        |                3.56 |           6.99 |          0.795 |        nan |                2 |               6.28 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.39 |                              7.29 |                 7.14 |
