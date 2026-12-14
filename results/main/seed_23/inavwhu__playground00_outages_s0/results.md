# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.26 |             6.63 |          1.41 |                1.54 |           1.57 |         1.11   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.97 |             5.28 |          2.76 |                1.48 |           1.34 |         0.25   |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.89 |             5.12 |          2.25 |                1.48 |           1.33 |         0.252  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      10.8  |            35.8  |         21.7  |                1.48 |           1.69 |        11.9    |          4 |              nan |             nan    |
| Static (bo)                           |       2.23 |             5.94 |          2.08 |                1.53 |           1.67 |         0.406  |          0 |              nan |             nan    |
| Library (bo)                          |       2.43 |             8.07 |          1.27 |                1.5  |           1.36 |         0.303  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       2.55 |             8.58 |          1.44 |                1.5  |           1.34 |         0.311  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       7.72 |            29.9  |          1.28 |                1.5  |           1.43 |        55.9    |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.58 |             3.41 |          1.8  |                1.48 |           1.32 |         0.0839 |        nan |                2 |               1.64 |
| Library + online update (bo)          |       2.17 |             6.68 |          1.28 |                1.5  |           1.41 |         0.152  |        nan |                2 |               1.75 |
| Raw GPS                               |       4.3  |            15.5  |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               4.86 |
| Baseline THETA0                       |       2.93 |             7.81 |          6.5  |                1.53 |           1.41 |        11.9    |          0 |              nan |               1.93 |
| Detector R (no tuning)                |       2.08 |             5.78 |          2.76 |                1.46 |           1.38 |         0.696  |         58 |              nan |             nan    |
| Static (llm)                          |       2.46 |             7.42 |          3.14 |                1.39 |           1.45 |         2.01   |          0 |              nan |             nan    |
| Library (llm)                         |       2.24 |             6.7  |          2.8  |                1.48 |           1.34 |         0.246  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       2.21 |             6.6  |          2.78 |                1.48 |           1.33 |         0.25   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       9.87 |            38.3  |          2.14 |                1.47 |           1.6  |         9.75   |          4 |              nan |             nan    |
| Library + online update (llm)         |       2.01 |             5.46 |          2.95 |                1.48 |           1.33 |         0.119  |        nan |                2 |               1.85 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.965 |                     1.93 |                               1.6 |                 0.75 |
