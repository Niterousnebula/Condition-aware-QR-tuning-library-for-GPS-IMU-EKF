# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.11 |             5.43 |          2.35 |                1.59 |           1.58 |          2.38  |          0 |              nan |            nan     |
| Library (gwo)                         |       1.8  |             4.52 |          2.32 |                1.5  |           1.33 |          0.24  |          4 |              nan |            nan     |
| Library, true condition (gwo)         |       1.78 |             4.48 |          2.25 |                1.5  |           1.33 |          0.242 |          2 |              nan |            nan     |
| Library, no plausibility filter (gwo) |       8.4  |            31    |          6.1  |                1.5  |           2.63 |         32.3   |          4 |              nan |            nan     |
| Static (bo)                           |       2.05 |             5.49 |          2.26 |                1.61 |           1.48 |          2.08  |          0 |              nan |            nan     |
| Library (bo)                          |       1.71 |             3.92 |          2.35 |                1.5  |           1.33 |          0.341 |          4 |              nan |            nan     |
| Library, true condition (bo)          |       1.72 |             3.94 |          2.4  |                1.5  |           1.33 |          0.344 |          2 |              nan |            nan     |
| Library, no plausibility filter (bo)  |       6.65 |            25    |          1.77 |                1.51 |           2.08 |        125     |          4 |              nan |            nan     |
| Library + online update (gwo)         |       1.67 |             3.88 |          1.91 |                1.5  |           1.34 |          0.167 |        nan |                2 |              1.15  |
| Library + online update (bo)          |       1.6  |             3    |          2.45 |                1.5  |           1.33 |          0.266 |        nan |                2 |              0.875 |
| Raw GPS                               |      12.1  |            13.7  |         44.1  |                1.49 |           1.33 |        nan     |        nan |              nan |              3.69  |
| Baseline THETA0                       |       3.01 |             7.46 |          7.51 |                1.42 |           1.38 |          9.42  |          0 |              nan |              1.97  |
| Sage-Husa (adaptive R)                |     238    |           348    |        263    |              262    |         224    |         10.3   |          0 |              nan |            nan     |
| Detector R (no tuning)                |       2.32 |             7.5  |          1.43 |                1.47 |           1.37 |          0.522 |         56 |              nan |            nan     |
| Static (llm)                          |       2.2  |             6.04 |          3.56 |                1.43 |           1.37 |         11.3   |          0 |              nan |            nan     |
| Library (llm)                         |       1.82 |             4.73 |          2.25 |                1.49 |           1.32 |          0.239 |          4 |              nan |            nan     |
| Library, true condition (llm)         |       1.82 |             4.78 |          2.17 |                1.49 |           1.32 |          0.242 |          2 |              nan |            nan     |
| Library, no plausibility filter (llm) |       9.27 |            33    |          7.57 |                1.51 |           3.74 |         50     |          4 |              nan |            nan     |
| Library + online update (llm)         |       1.73 |             4.11 |          2.18 |                1.49 |           1.34 |          0.168 |        nan |                2 |              1.5   |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.968 |                     1.97 |                              1.74 |                 0.74 |
