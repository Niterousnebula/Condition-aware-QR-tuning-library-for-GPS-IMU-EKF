# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.82 |             20.6 |          7.74 |                1.53 |           1.71 |         10.1   |          0 |              nan |             nan    |
| Library (gwo)                         |       5.9  |             21.8 |          2.34 |                1.49 |           2.14 |          1.72  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       4.43 |             15.1 |          4.98 |                1.49 |           1.96 |          0.437 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       5.77 |             17.3 |         13.3  |                1.51 |           1.49 |         61.3   |          2 |              nan |             nan    |
| Static (bo)                           |      11.1  |             20.8 |         36.9  |                1.89 |           1.9  |        123     |          0 |              nan |             nan    |
| Library (bo)                          |       5.72 |             21.1 |          1.97 |                1.49 |           2.07 |          1.49  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       4.11 |             14.5 |          2.45 |                1.49 |           1.87 |          0.378 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       5.36 |             19.9 |          2.78 |                1.49 |           1.77 |         43.6   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       6.07 |             22.3 |          2.36 |                1.49 |           2.24 |          1.58  |        nan |                2 |               4.08 |
| Library + online update (bo)          |       5.86 |             21.6 |          1.97 |                1.49 |           2.13 |          1.34  |        nan |                2 |               3.97 |
| Raw GPS                               |      12.7  |             20.4 |         44.1  |                1.49 |           1.57 |        nan     |        nan |              nan |               3.66 |
| Baseline THETA0                       |       5.81 |             20.8 |          6.43 |                1.52 |           1.84 |          3.07  |          0 |              nan |               4.01 |
| Sage-Husa (adaptive R)                |       5.54 |             15.6 |          4.5  |                1.49 |           4.03 |          1.52  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       5.79 |             21.5 |          2.64 |                1.49 |           1.94 |          1.18  |         49 |              nan |             nan    |
| Static (llm)                          |       5.92 |             20.6 |          8.72 |                1.5  |           1.71 |         12.9   |          0 |              nan |             nan    |
| Library (llm)                         |       6.29 |             22.3 |          7.1  |                1.49 |           2.17 |          1.86  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       4.88 |             16.2 |          7.21 |                1.49 |           1.97 |          0.519 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.41 |             15.5 |          5.02 |                1.5  |           1.58 |         88.3   |          2 |              nan |             nan    |
| Library + online update (llm)         |       6.44 |             22.9 |          7.1  |                1.49 |           2.26 |          1.78  |        nan |                2 |               4.14 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.55 |                     4.01 |                             0.868 |                0.782 |
