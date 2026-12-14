# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.75 |             7.01 |          3.44 |                1.38 |           2.06 |          6.88  |          0 |              nan |             nan    |
| Library (gwo)                         |       2.18 |             6.34 |          2.51 |                1.49 |           1.41 |          0.303 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       2.15 |             6.27 |          2.51 |                1.49 |           1.37 |          0.304 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      10.2  |            38.7  |          3.49 |                1.48 |           2.65 |         24.1   |          4 |              nan |             nan    |
| Static (bo)                           |       3.4  |             6.03 |          5.82 |                1.3  |           2.88 |          0.17  |          0 |              nan |             nan    |
| Library (bo)                          |       2.16 |             6.25 |          2.47 |                1.49 |           1.41 |          0.34  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       2.12 |             6.15 |          2.44 |                1.49 |           1.37 |          0.342 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      12.7  |            46.7  |          4.78 |                1.49 |           4.67 |         36     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       2.11 |             5.92 |          2.52 |                1.49 |           1.41 |          0.16  |        nan |                2 |               1.31 |
| Library + online update (bo)          |       2.06 |             5.65 |          2.52 |                1.49 |           1.41 |          0.193 |        nan |                2 |               1.14 |
| Raw GPS                               |       4.26 |            15.3  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.69 |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |         11.8   |          0 |              nan |               2.24 |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |          0.45  |         57 |              nan |             nan    |
| Static (llm)                          |       2.55 |             8.09 |          1.64 |                1.51 |           1.55 |          1.56  |          0 |              nan |             nan    |
| Library (llm)                         |       2.14 |             6.49 |          1.43 |                1.49 |           1.41 |          0.359 |          4 |              nan |             nan    |
| Library, true condition (llm)         |       2.11 |             6.45 |          1.37 |                1.48 |           1.37 |          0.363 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      25.1  |            65.7  |         70.6  |                1.51 |           3.89 |         31.6   |          4 |              nan |             nan    |
| Library + online update (llm)         |       2.1  |             6.22 |          1.4  |                1.49 |           1.43 |          0.239 |        nan |                2 |               1.25 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.04 |                     2.24 |                              1.32 |                0.745 |
