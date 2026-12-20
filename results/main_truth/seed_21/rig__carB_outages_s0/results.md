# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       31.4 |            11.9  |     93.7      |                3.91 |           6.95 |          8.07  |          0 |              nan |             nan    |
| Library (gwo)                         |       76.6 |            10.2  |    233        |                4.74 |           7.65 |          1.2   |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       80.1 |            10.5  |    244        |                4.84 |           7.81 |          1.44  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      131   |            11.7  |    401        |                5.11 |           7.39 |          2.12  |          4 |              nan |             nan    |
| Static (bo)                           |       42   |            11.5  |    126        |                4.41 |           7.33 |        115     |          0 |              nan |             nan    |
| Library (bo)                          |       15   |            11.5  |     40.8      |                2.96 |           6.68 |          0.58  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       36.6 |            12.4  |    110        |                3.05 |           6.82 |          0.705 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      136   |            18.8  |    416        |                2.99 |           6.28 |          5.48  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       75.5 |            14.6  |    230        |                4.72 |           8.28 |          1.01  |        nan |                2 |               6.88 |
| Library + online update (bo)          |       13.6 |            10.4  |     35.8      |                2.94 |           7.1  |          0.448 |        nan |                2 |               5.76 |
| Raw GPS                               |       94   |            18.9  |    287        |                2.56 |           5.93 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |       61   |            11.3  |    185        |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Sage-Husa (adaptive R)                |      450   |            16.1  |      1.35e+03 |              252    |          64.1  |          1.31  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       63.6 |            15    |    193        |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |       16.9 |            11.5  |     46.9      |                4.36 |           7.23 |         10.3   |          0 |              nan |             nan    |
| Library (llm)                         |       50.9 |             9.64 |    154        |                3.82 |           7.63 |          3.16  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       44.1 |             9.52 |    133        |                3.78 |           7.68 |          3.4   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       54.7 |            13.8  |    166        |                3.73 |           6.62 |          5.56  |          4 |              nan |             nan    |
| Library + online update (llm)         |       60.1 |            13.3  |    182        |                3.75 |           7.74 |          2.94  |        nan |                2 |               6.91 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.99 |                     6.32 |                              8.04 |                 7.21 |
