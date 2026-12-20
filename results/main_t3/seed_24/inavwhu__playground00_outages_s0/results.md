# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.01 |             3.05 |          2.49 |                1.59 |           1.87 |         2.89   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.55 |             2.29 |          2.46 |                1.47 |           1.37 |         0.17   |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       1.53 |             2.24 |          2.54 |                1.48 |           1.34 |         0.17   |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       2.85 |             9.49 |          2.95 |                1.46 |           1.41 |         1.04   |          4 |              nan |             nan    |
| Static (bo)                           |       1.8  |             3.3  |          1.88 |                1.53 |           1.63 |         5.8    |          0 |              nan |             nan    |
| Library (bo)                          |       1.46 |             2.2  |          1.75 |                1.49 |           1.36 |         0.147  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       1.43 |             2.13 |          1.62 |                1.49 |           1.34 |         0.149  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.36 |            15.5  |          4.57 |                1.49 |           1.55 |         2.63   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.54 |             2.19 |          2.57 |                1.47 |           1.37 |         0.122  |        nan |                2 |               1.3  |
| Library + online update (bo)          |       1.42 |             1.97 |          1.65 |                1.49 |           1.35 |         0.0799 |        nan |                2 |               1.13 |
| Raw GPS                               |      12    |            12.8  |         44.1  |                1.49 |           1.34 |       nan      |        nan |              nan |               3.96 |
| Baseline THETA0                       |       1.97 |             4.79 |          3.05 |                1.45 |           1.43 |         7.3    |          0 |              nan |               1.96 |
| Sage-Husa (adaptive R)                |     307    |           420    |        355    |              343    |         291    |        11.8    |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.87 |             4.97 |          1.79 |                1.47 |           1.39 |         0.286  |         55 |              nan |             nan    |
| Static (llm)                          |       1.95 |             4.92 |          2.03 |                1.45 |           1.5  |         2.24   |          0 |              nan |             nan    |
| Library (llm)                         |       1.5  |             2.59 |          1.54 |                1.47 |           1.38 |         0.164  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.47 |             2.56 |          1.58 |                1.48 |           1.34 |         0.166  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.93 |            14.5  |          1.11 |                1.47 |           1.43 |         1.72   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.47 |             2.45 |          1.59 |                1.48 |           1.36 |         0.099  |        nan |                2 |               1.31 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.963 |                     1.96 |                              2.47 |                0.736 |
