# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.03 |             5.32 |          2.79 |               1.08  |           1.34 |          3.69  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.9  |             2.96 |          4.92 |               0.883 |           1.25 |          0.52  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       1.87 |             2.87 |          4.88 |               0.883 |           1.21 |          0.533 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      33.3  |            37.2  |        120    |               1.24  |           4.16 |         89.2   |          4 |              nan |             nan    |
| Static (bo)                           |       3.13 |             4.93 |          9.55 |               1.31  |           1.4  |          2.78  |          0 |              nan |             nan    |
| Library (bo)                          |       1.51 |             2.81 |          2.42 |               0.889 |           1.24 |          0.506 |          4 |              nan |             nan    |
| Library, true condition (bo)          |       1.48 |             2.73 |          2.44 |               0.889 |           1.21 |          0.513 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      22.6  |            47.7  |         68.4  |               0.923 |           5.1  |        158     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.72 |             1.08 |          4.9  |               0.883 |           1.2  |          0.338 |        nan |                2 |               2.61 |
| Library + online update (bo)          |       1.33 |             1.31 |          2.46 |               0.889 |           1.21 |          0.326 |        nan |                2 |               2.62 |
| Raw GPS                               |       4.23 |            14.7  |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.35 |
| Baseline THETA0                       |       2.14 |             6.33 |          2.23 |               0.891 |           1.25 |          8.38  |          0 |              nan |               3.12 |
| Detector R (no tuning)                |       2.49 |             7.85 |          2.26 |               0.891 |           1.28 |          0.757 |         68 |              nan |             nan    |
| Static (llm)                          |       2.42 |             7.38 |          2.65 |               0.892 |           1.29 |          4.34  |          0 |              nan |             nan    |
| Library (llm)                         |       1.44 |             2.98 |          1.38 |               0.891 |           1.25 |          0.53  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       1.41 |             2.95 |          1.37 |               0.891 |           1.21 |          0.536 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      31    |            33.1  |        112    |               1.17  |           4.67 |         90.3   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.22 |             1.44 |          1.37 |               0.891 |           1.2  |          0.363 |        nan |                2 |               2.6  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.32 |                     3.12 |                              2.11 |                0.828 |
