# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.79 |             8.57 |          4.23 |                1.44 |           1.46 |         7.75   |          0 |              nan |             nan    |
| Library (gwo)                         |       3    |             7.88 |          6.8  |                1.49 |           1.44 |         0.278  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       2.79 |             7    |          6.55 |                1.48 |           1.39 |         0.281  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.36 |            14.1  |          8.03 |                1.52 |           1.43 |         1.46   |          4 |              nan |             nan    |
| Static (bo)                           |       2.51 |             8.24 |          1.6  |                1.48 |           1.42 |         0.288  |          0 |              nan |             nan    |
| Library (bo)                          |       2.95 |             8.38 |          5.66 |                1.58 |           1.5  |         0.225  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       2.8  |             7.42 |          5.95 |                1.59 |           1.47 |         0.232  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       3.22 |             9.89 |          5.55 |                1.58 |           1.51 |         0.326  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       3.11 |             8.5  |          6.85 |                1.48 |           1.44 |         0.14   |        nan |                2 |               1.43 |
| Library + online update (bo)          |       3.22 |             9.65 |          5.9  |                1.58 |           1.51 |         0.0835 |        nan |                2 |               1.47 |
| Raw GPS                               |      12.2  |            15.4  |         44.1  |                1.49 |           1.35 |       nan      |        nan |              nan |               4.69 |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |        11.8    |          0 |              nan |               2.24 |
| Sage-Husa (adaptive R)                |       3.15 |             9.85 |          5.55 |                1.48 |           1.33 |         1.74   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |         0.45   |         57 |              nan |             nan    |
| Static (llm)                          |       2.67 |             8.91 |          1.62 |                1.46 |           1.45 |         5.26   |          0 |              nan |             nan    |
| Library (llm)                         |       3.05 |             7.92 |          6.98 |                1.49 |           1.48 |         0.28   |          4 |              nan |             nan    |
| Library, true condition (llm)         |       2.82 |             7.02 |          6.61 |                1.48 |           1.43 |         0.282  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.87 |            11.7  |          7.85 |                1.5  |           1.49 |         1.45   |          4 |              nan |             nan    |
| Library + online update (llm)         |       3.19 |             8.67 |          7.04 |                1.48 |           1.51 |         0.159  |        nan |                2 |               1.32 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.04 |                     2.24 |                              1.32 |                0.745 |
