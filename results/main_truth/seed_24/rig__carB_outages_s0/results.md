# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       75.7 |            10.8  |    231        |                3.4  |           6.36 |          3.5   |          0 |              nan |             nan    |
| Library (gwo)                         |       46.4 |            10.2  |    140        |                4.77 |           7.05 |          0.696 |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       42.5 |            10.7  |    128        |                4.89 |           7.49 |          0.839 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       41.8 |            10.3  |    126        |                4.85 |           7.15 |          0.896 |          4 |              nan |             nan    |
| Static (bo)                           |       74.9 |             8.2  |    228        |                5.05 |           7.5  |         28.7   |          0 |              nan |             nan    |
| Library (bo)                          |       59.9 |            10.2  |    182        |                5.39 |           7.72 |          1.74  |          5 |              nan |             nan    |
| Library, true condition (bo)          |       63.6 |            10.4  |    193        |                5.38 |           8.51 |          2.41  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       42.1 |            10.8  |    127        |                5.46 |           7.63 |          3.72  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       38.9 |             7.59 |    117        |                4.96 |           7.48 |          0.662 |        nan |                2 |               6.09 |
| Library + online update (bo)          |       53.2 |             7.92 |    161        |                5.44 |           8.16 |          1.68  |        nan |                2 |               6.09 |
| Raw GPS                               |       93.9 |            13.8  |    287        |                2.56 |           5.73 |        nan     |        nan |              nan |               6.02 |
| Baseline THETA0                       |       70.2 |             9.02 |    214        |                4    |           6.89 |          1.14  |          0 |              nan |               6.13 |
| Sage-Husa (adaptive R)                |      496   |            20.6  |      1.46e+03 |              372    |          87.8  |          1.37  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       71   |             8.36 |    216        |                3.96 |           7.06 |          0.738 |         37 |              nan |             nan    |
| Static (llm)                          |       94.8 |             7.29 |    289        |                7.78 |           9.77 |          6.12  |          0 |              nan |             nan    |
| Library (llm)                         |      121   |             8.82 |    368        |                8.83 |           9.88 |          4.66  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      110   |             7.58 |    335        |                9.02 |          11    |          3.79  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      122   |             8.48 |    372        |                8.83 |          10.2  |          4.87  |          4 |              nan |             nan    |
| Library + online update (llm)         |      108   |             9.27 |    331        |                9.01 |          10.1  |          3.7   |        nan |                2 |               8.25 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.01 |                     6.13 |                              5.57 |                  7.3 |
