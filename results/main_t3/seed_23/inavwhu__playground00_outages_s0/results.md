# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.08 |             4.59 |          3.01 |                1.53 |           1.65 |         2.6    |          0 |              nan |             nan    |
| Library (gwo)                         |       1.72 |             3.55 |          2.87 |                1.49 |           1.34 |         0.177  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       1.69 |             3.42 |          2.88 |                1.49 |           1.33 |         0.163  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       7.89 |            29.6  |          6.5  |                1.48 |           1.86 |        49.4    |          4 |              nan |             nan    |
| Static (bo)                           |       2.01 |             4.57 |          3.04 |                1.52 |           1.55 |         1.54   |          0 |              nan |             nan    |
| Library (bo)                          |       1.86 |             3.62 |          3.91 |                1.49 |           1.34 |         0.102  |          2 |              nan |             nan    |
| Library, true condition (bo)          |       1.84 |             3.53 |          3.9  |                1.49 |           1.32 |         0.0941 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       8.31 |            31.6  |          3.88 |                1.49 |           2.04 |        68.7    |          2 |              nan |             nan    |
| Library + online update (gwo)         |       1.69 |             3.4  |          2.87 |                1.49 |           1.34 |         0.139  |        nan |                2 |               1.27 |
| Library + online update (bo)          |       1.83 |             3.44 |          3.91 |                1.49 |           1.33 |         0.101  |        nan |                2 |               1.32 |
| Raw GPS                               |      12.4  |            18.1  |         44.1  |                1.49 |           1.37 |       nan      |        nan |              nan |               4.5  |
| Baseline THETA0                       |       2.53 |             7.37 |          4.24 |                1.44 |           1.38 |        14.7    |          0 |              nan |               1.92 |
| Sage-Husa (adaptive R)                |      11.1  |            21.4  |         15.7  |                1.64 |           9.59 |         3.03   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.92 |             4.83 |          2.9  |                1.46 |           1.35 |         0.322  |         53 |              nan |             nan    |
| Static (llm)                          |       2.04 |             5.9  |          1.83 |                1.48 |           1.4  |         2.54   |          0 |              nan |             nan    |
| Library (llm)                         |       1.6  |             3.41 |          1.5  |                1.48 |           1.38 |         0.223  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.56 |             3.3  |          1.42 |                1.48 |           1.34 |         0.214  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       2.74 |             8.96 |          2.56 |                1.49 |           1.48 |         6.92   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.46 |             2.53 |          1.5  |                1.48 |           1.34 |         0.139  |        nan |                2 |               1.67 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.964 |                     1.92 |                              1.52 |                0.751 |
