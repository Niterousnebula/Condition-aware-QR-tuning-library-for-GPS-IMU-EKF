# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.35 |             7.38 |          1.58 |                1.56 |           1.44 |         1.3    |          0 |              nan |             nan    |
| Library (gwo)                         |       2.6  |             7.59 |          4.48 |                1.48 |           1.38 |         0.245  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       2.65 |             7.74 |          4.73 |                1.49 |           1.36 |         0.25   |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      19.3  |            35.5  |         61.8  |                1.48 |           6.06 |         7.48   |          4 |              nan |             nan    |
| Static (bo)                           |       2.21 |             6.32 |          2.21 |                1.66 |           1.5  |         0.41   |          0 |              nan |             nan    |
| Library (bo)                          |       1.72 |             2.83 |          3.59 |                1.49 |           1.33 |         0.449  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.68 |             2.74 |          3.42 |                1.49 |           1.32 |         0.453  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      31.7  |           114    |         40    |                1.43 |           8.22 |       409      |          4 |              nan |             nan    |
| Library + online update (gwo)         |       2.48 |             6.86 |          4.66 |                1.48 |           1.37 |         0.0915 |        nan |                2 |               2.06 |
| Library + online update (bo)          |       1.66 |             2.66 |          3.35 |                1.49 |           1.32 |         0.354  |        nan |                2 |               1.53 |
| Raw GPS                               |      12.2  |            15.4  |         44.1  |                1.49 |           1.51 |       nan      |        nan |              nan |               4.86 |
| Baseline THETA0                       |       2.93 |             7.81 |          6.5  |                1.53 |           1.41 |        11.9    |          0 |              nan |               1.93 |
| Sage-Husa (adaptive R)                |     149    |           267    |        175    |              128    |         135    |        14.9    |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.08 |             5.78 |          2.76 |                1.46 |           1.38 |         0.696  |         58 |              nan |             nan    |
| Static (llm)                          |       2.52 |             8.06 |          2.39 |                1.55 |           1.42 |         2.6    |          0 |              nan |             nan    |
| Library (llm)                         |       4.74 |             5.35 |         16.7  |                1.49 |           1.32 |         0.594  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       4.73 |             5.08 |         16.8  |                1.49 |           1.32 |         0.602  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      48.7  |           189    |         15    |                1.49 |           7.5  |       638      |          4 |              nan |             nan    |
| Library + online update (llm)         |       4.64 |             4.09 |         16.7  |                1.49 |           1.32 |         0.466  |        nan |                2 |               1.64 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.965 |                     1.93 |                               1.6 |                 0.75 |
