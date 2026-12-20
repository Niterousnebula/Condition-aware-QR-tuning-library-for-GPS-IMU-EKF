# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       69.9 |             5.46 |    211        |                9.29 |          12.4  |          6.32  |          0 |              nan |             nan    |
| Library (gwo)                         |       43.3 |            13.1  |    130        |                3.53 |           7.44 |          0.752 |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       34.4 |             9.82 |    103        |                3.43 |           6.96 |          0.653 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       75.3 |            13.9  |    229        |                3.58 |           6.79 |          0.987 |          4 |              nan |             nan    |
| Static (bo)                           |      138   |            16.2  |    422        |                3.06 |           6.24 |         29.7   |          0 |              nan |             nan    |
| Library (bo)                          |       29.4 |            12.8  |     86.6      |                3.07 |           8.03 |          1.86  |          5 |              nan |             nan    |
| Library, true condition (bo)          |       37   |             9.71 |    111        |                3    |           7.4  |          1.54  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      165   |            14.5  |    503        |                2.91 |           6.58 |         10.4   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       43.3 |            13.1  |    130        |                3.52 |           7.44 |          0.745 |        nan |                1 |               4.24 |
| Library + online update (bo)          |       29.4 |            12.8  |     86.6      |                3.04 |           8.03 |          1.68  |        nan |                1 |               4.58 |
| Raw GPS                               |       94   |            17.4  |    287        |                2.56 |           5.92 |        nan     |        nan |              nan |               3.46 |
| Baseline THETA0                       |       61.9 |            14.3  |    188        |                4.04 |           7.12 |          0.81  |          0 |              nan |               4.9  |
| Sage-Husa (adaptive R)                |      488   |            23.8  |      1.45e+03 |              329    |          76.5  |          1.31  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       61.9 |            14.3  |    188        |                4.04 |           7.12 |          0.81  |          0 |              nan |             nan    |
| Static (llm)                          |       99.2 |             7.5  |    302        |                6.77 |           9.09 |          6.26  |          0 |              nan |             nan    |
| Library (llm)                         |      102   |            13.5  |    310        |                3.87 |           8.92 |          6.89  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      101   |            10.2  |    309        |                3.87 |           8.33 |          6.32  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      108   |            12.3  |    330        |                3.87 |           7.04 |         10.4   |          4 |              nan |             nan    |
| Library + online update (llm)         |      102   |            13.5  |    310        |                3.87 |           8.94 |          6.64  |        nan |                1 |               5.37 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.64 |                      4.9 |                              6.07 |                 7.17 |
