# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       93.7 |             4.97 |    284        |                8.51 |          14.5  |          8.85  |          0 |              nan |             nan    |
| Library (gwo)                         |       43   |             7.87 |    130        |                3.1  |           6.92 |          0.803 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       50.5 |             6.1  |    154        |                3.11 |           6.79 |          0.722 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       90.6 |             9.16 |    276        |                3.09 |           6.37 |          1.13  |          4 |              nan |             nan    |
| Static (bo)                           |       23.3 |            11.8  |     68.7      |                2.69 |           5.94 |          3.84  |          0 |              nan |             nan    |
| Library (bo)                          |       57.4 |             8.24 |    175        |                3.04 |           6.74 |          0.557 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       60.2 |             6.23 |    183        |                3.04 |           6.57 |          0.499 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       64.5 |             9.38 |    197        |                3    |           6.3  |          0.775 |          4 |              nan |             nan    |
| Library + online update (gwo)         |       44.3 |             7.83 |    134        |                3.11 |           6.84 |          0.824 |        nan |                2 |               8.85 |
| Library + online update (bo)          |       58   |             8.21 |    176        |                3.05 |           6.66 |          0.547 |        nan |                2 |               8.68 |
| Raw GPS                               |       93.9 |             9.83 |    287        |                2.56 |           5.78 |        nan     |        nan |              nan |               7.46 |
| Baseline THETA0                       |       63.4 |             7.46 |    193        |                3.95 |           7    |          0.816 |          0 |              nan |               9.32 |
| Sage-Husa (adaptive R)                |      452   |            17    |      1.35e+03 |              265    |          66.6  |          1.32  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       63.3 |             7.42 |    193        |                3.95 |           7    |          0.815 |          4 |              nan |             nan    |
| Static (llm)                          |      113   |             7.51 |    345        |                4.19 |           7.14 |         17.1   |          0 |              nan |             nan    |
| Library (llm)                         |      110   |             6.03 |    336        |                7.54 |           8.53 |          4.71  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      106   |             4.78 |    323        |                7.64 |           9.52 |          4.74  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      111   |             6.04 |    340        |                7.48 |           8.78 |          4.95  |          4 |              nan |             nan    |
| Library + online update (llm)         |      110   |             5.97 |    336        |                7.54 |           8.52 |          4.7   |        nan |                2 |              12.8  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.94 |                     9.32 |                              5.74 |                 7.38 |
