# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       1.92 |             3.98 |          1.9  |                1.49 |           1.68 |         4.09   |          0 |              nan |             nan    |
| Library (gwo)                         |       1.85 |             3.64 |          3.16 |                1.49 |           1.47 |         0.198  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.81 |             3.54 |          3.15 |                1.49 |           1.43 |         0.215  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       7.83 |            22.2  |          2.98 |                1.49 |           5.89 |        27.3    |          3 |              nan |             nan    |
| Static (bo)                           |       2.62 |             3.64 |          5.25 |                1.47 |           2.22 |         0.366  |          0 |              nan |             nan    |
| Library (bo)                          |       1.63 |             2.86 |          1.97 |                1.48 |           1.46 |         0.205  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.6  |             2.78 |          2.03 |                1.48 |           1.43 |         0.212  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       8.19 |            23    |         20.6  |                1.5  |           2.14 |       126      |          3 |              nan |             nan    |
| Library + online update (gwo)         |       1.7  |             2.74 |          3.15 |                1.48 |           1.4  |         0.0923 |        nan |                2 |               1.69 |
| Library + online update (bo)          |       1.58 |             2.45 |          2.16 |                1.48 |           1.43 |         0.132  |        nan |                2 |               1.33 |
| Raw GPS                               |       4.18 |            15    |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               4.85 |
| Baseline THETA0                       |       2.17 |             6.23 |          1.86 |                1.49 |           1.5  |        10.8    |          0 |              nan |               2.02 |
| Detector R (no tuning)                |       3.87 |            14    |          2.37 |                1.49 |           1.48 |         1.03   |         53 |              nan |             nan    |
| Static (llm)                          |       2.12 |             5.48 |          2.15 |                1.48 |           1.61 |         4.46   |          0 |              nan |             nan    |
| Library (llm)                         |       1.66 |             2.92 |          2.37 |                1.49 |           1.45 |         0.254  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.65 |             2.92 |          2.43 |                1.49 |           1.42 |         0.272  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       6.1  |            22    |          4.68 |                1.5  |           2.29 |        42.7    |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.58 |             2.55 |          2.45 |                1.49 |           1.38 |         0.151  |        nan |                2 |               1.48 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.998 |                     2.02 |                              1.57 |                0.767 |
