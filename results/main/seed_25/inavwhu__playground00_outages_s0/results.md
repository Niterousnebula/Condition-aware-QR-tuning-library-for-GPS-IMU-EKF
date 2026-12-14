# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.31 |             6.58 |          1.51 |                1.64 |           1.65 |         2.17   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.36 |             6.14 |          4.65 |                1.48 |           1.38 |         0.261  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       2.37 |             5.99 |          4.94 |                1.48 |           1.36 |         0.266  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       5.13 |            11.2  |         15.5  |                1.48 |           1.51 |        60      |          4 |              nan |             nan    |
| Static (bo)                           |       2.29 |             6.72 |          1.32 |                1.49 |           1.6  |         2.4    |          0 |              nan |             nan    |
| Library (bo)                          |       2.35 |             6.75 |          3.42 |                1.49 |           1.43 |         0.185  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       2.37 |             6.99 |          3.3  |                1.49 |           1.41 |         0.187  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       3.28 |            11.7  |          1.9  |                1.49 |           1.4  |        79.2    |          4 |              nan |             nan    |
| Library + online update (gwo)         |       2.31 |             6.26 |          4.14 |                1.48 |           1.36 |         0.119  |        nan |                2 |               1.93 |
| Library + online update (bo)          |       2.22 |             6.04 |          3.7  |                1.49 |           1.37 |         0.0904 |        nan |                2 |               1.72 |
| Raw GPS                               |       4.58 |            16.6  |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               4.77 |
| Baseline THETA0                       |       2.47 |             7.17 |          2.76 |                1.45 |           1.61 |        13.3    |          0 |              nan |               2.14 |
| Detector R (no tuning)                |       3.41 |            12.3  |          1.52 |                1.48 |           1.35 |         0.923  |         56 |              nan |             nan    |
| Static (llm)                          |       2.39 |             7.04 |          1.62 |                1.51 |           1.65 |        10.4    |          0 |              nan |             nan    |
| Library (llm)                         |       2.31 |             6.92 |          2.52 |                1.49 |           1.43 |         0.271  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       2.33 |             7.09 |          2.57 |                1.49 |           1.42 |         0.281  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       5.08 |            18.8  |          3.01 |                1.49 |           1.71 |        33.5    |          4 |              nan |             nan    |
| Library + online update (llm)         |       2.13 |             6.17 |          2.54 |                1.49 |           1.36 |         0.121  |        nan |                2 |               1.48 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.01 |                     2.14 |                              1.32 |                0.739 |
