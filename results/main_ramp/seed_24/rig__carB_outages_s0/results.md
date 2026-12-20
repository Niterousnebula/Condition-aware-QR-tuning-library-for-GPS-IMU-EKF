# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      109   |            12.7  |    332        |                3.02 |           6.58 |           2.72 |          0 |              nan |             nan    |
| Library (gwo)                         |       61.7 |             9.02 |    186        |                8.11 |          10.6  |           3.74 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |      166   |             8.71 |    506        |                8.51 |          11.3  |           2.58 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       66.3 |             9.02 |    200        |                8.28 |          11.2  |           3.97 |          0 |              nan |             nan    |
| Static (bo)                           |       77.9 |            11.5  |    237        |                3.7  |           7.1  |          69.2  |          0 |              nan |             nan    |
| Library (bo)                          |       82.5 |             9.9  |    251        |                4.92 |           8.84 |           1.53 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       69.4 |             9.62 |    211        |                4.93 |           8.61 |           1.09 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       80.3 |             9.9  |    244        |                4.93 |           8.39 |           1.77 |          0 |              nan |             nan    |
| Library + online update (gwo)         |       61.7 |             9.02 |    186        |                7.73 |          10.5  |           3.85 |        nan |                1 |               8.38 |
| Library + online update (bo)          |       82.5 |             9.9  |    251        |                5.55 |           8.87 |           1.54 |        nan |                1 |               4.82 |
| Raw GPS                               |       93.9 |            12.3  |    287        |                2.56 |           6.15 |         nan    |        nan |              nan |               4.17 |
| Baseline THETA0                       |       57.4 |            10.6  |    174        |                4.11 |           7.51 |           0.93 |          0 |              nan |               4.97 |
| Sage-Husa (adaptive R)                |      458   |            19.7  |      1.38e+03 |              203    |          57.5  |           1.24 |          0 |              nan |             nan    |
| Detector R (no tuning)                |       57.4 |            10.6  |    174        |                4.11 |           7.51 |           0.93 |          0 |              nan |             nan    |
| Static (llm)                          |      102   |            13    |    312        |                2.63 |           6.43 |           7.94 |          0 |              nan |             nan    |
| Library (llm)                         |       60.7 |            11.7  |    183        |                2.73 |          11.4  |          22.9  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      109   |             8.22 |    331        |                2.74 |           9.44 |          13.4  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      122   |            12.6  |    374        |                2.7  |           6.49 |          58.1  |          0 |              nan |             nan    |
| Library + online update (llm)         |       60.7 |            11.7  |    183        |                2.73 |          11.4  |          23.3  |        nan |                1 |               5.52 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              6.6 |                     4.97 |                              6.46 |                  7.1 |
