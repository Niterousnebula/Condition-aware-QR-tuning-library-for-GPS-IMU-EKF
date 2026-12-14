# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.39 |             7.17 |          2.15 |                1.63 |           1.55 |         3.81   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.06 |             6.12 |          1.98 |                1.49 |           1.34 |         0.156  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       2.1  |             6.29 |          2.04 |                1.49 |           1.33 |         0.157  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       2.71 |             7.94 |          3.07 |                1.51 |           1.75 |        28.2    |          2 |              nan |             nan    |
| Static (bo)                           |       2.37 |             7.07 |          2.26 |                1.58 |           1.53 |        47.3    |          0 |              nan |             nan    |
| Library (bo)                          |       1.87 |             5.11 |          1.67 |                1.5  |           1.36 |         0.0988 |          2 |              nan |             nan    |
| Library, true condition (bo)          |       1.91 |             5.49 |          1.42 |                1.5  |           1.33 |         0.0989 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       2.8  |             9.72 |          1.43 |                1.5  |           1.34 |        32      |          2 |              nan |             nan    |
| Library + online update (gwo)         |       2.08 |             6.16 |          1.98 |                1.49 |           1.35 |         0.108  |        nan |                2 |               3.3  |
| Library + online update (bo)          |       1.87 |             5.11 |          1.67 |                1.5  |           1.35 |         0.0968 |        nan |                2 |               2.97 |
| Raw GPS                               |       4.5  |            16.2  |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               5.02 |
| Baseline THETA0                       |       2.59 |             8.6  |          1.42 |                1.47 |           1.44 |        11.7    |          0 |              nan |               2.48 |
| Detector R (no tuning)                |       2.28 |             6.76 |          1.84 |                1.47 |           1.53 |         0.441  |         54 |              nan |             nan    |
| Static (llm)                          |       2.63 |             8.67 |          1.49 |                1.49 |           1.48 |         6.53   |          0 |              nan |             nan    |
| Library (llm)                         |       1.97 |             5.39 |          2.65 |                1.49 |           1.32 |         0.183  |          2 |              nan |             nan    |
| Library, true condition (llm)         |       1.98 |             5.48 |          2.54 |                1.49 |           1.33 |         0.188  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.61 |            11    |          6.61 |                1.49 |           1.6  |        17.6    |          2 |              nan |             nan    |
| Library + online update (llm)         |       2.02 |             5.61 |          2.54 |                1.49 |           1.35 |         0.095  |        nan |                2 |               3.43 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.1 |                     2.48 |                              1.52 |                0.751 |
