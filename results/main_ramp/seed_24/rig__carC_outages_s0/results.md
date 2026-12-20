# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      108   |             17.6 |           222 |                5.3  |           8.65 |          1.09  |          0 |              nan |             nan    |
| Library (gwo)                         |      148   |             19.6 |           304 |                3.49 |           8.98 |          1.32  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |      147   |             17.2 |           302 |                3.48 |           8.38 |          0.689 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      151   |             19.6 |           312 |                3.53 |           7.03 |          1.98  |          0 |              nan |             nan    |
| Static (bo)                           |       88.3 |             19.8 |           181 |                3.46 |           6.79 |          7.62  |          0 |              nan |             nan    |
| Library (bo)                          |      171   |             20.1 |           353 |                3.01 |           7.69 |          0.156 |          0 |              nan |             nan    |
| Library, true condition (bo)          |      182   |             19.3 |           375 |                3.04 |           7.09 |          0.135 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      162   |             20.1 |           333 |                3.97 |           7.16 |          0.609 |          0 |              nan |             nan    |
| Library + online update (gwo)         |      148   |             19.6 |           304 |                3.53 |           8.98 |          1.31  |        nan |                1 |               9.47 |
| Library + online update (bo)          |      171   |             20.1 |           353 |                2.99 |           7.7  |          0.156 |        nan |                1 |               9.49 |
| Raw GPS                               |      138   |             19.1 |           285 |                2.67 |           6.25 |        nan     |        nan |              nan |               9.1  |
| Baseline THETA0                       |      283   |             18.1 |           584 |                5.73 |          10.3  |          2.73  |          0 |              nan |              10.9  |
| Sage-Husa (adaptive R)                |      234   |             22.5 |           476 |               30.9  |          49.3  |          1.47  |          0 |              nan |             nan    |
| Detector R (no tuning)                |      283   |             18.1 |           584 |                5.73 |          10.3  |          2.73  |          0 |              nan |             nan    |
| Static (llm)                          |      219   |             19.5 |           450 |                4.55 |           7.21 |         11.1   |          0 |              nan |             nan    |
| Library (llm)                         |      198   |             19.6 |           407 |                3.81 |          10.5  |          2.51  |          0 |              nan |             nan    |
| Library, true condition (llm)         |      209   |             16.3 |           431 |                3.62 |           9.42 |          2.1   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      190   |             19.6 |           391 |                4.42 |           8.34 |          3.37  |          0 |              nan |             nan    |
| Library + online update (llm)         |      198   |             19.6 |           407 |                3.81 |          10.5  |          2.5   |        nan |                1 |              12    |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.87 |                     10.9 |                              13.2 |                 7.55 |
