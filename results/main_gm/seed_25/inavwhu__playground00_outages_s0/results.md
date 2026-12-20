# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       6.94 |             26.3 |          3.26 |                1.48 |           1.77 |         41     |          0 |              nan |             nan    |
| Library (gwo)                         |       7.64 |             29.2 |          2.83 |                1.51 |           1.77 |          3.59  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       7.52 |             28.6 |          2.3  |                1.51 |           2.04 |          0.665 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       9.44 |             34.9 |          4.08 |                1.53 |           3.35 |         55.5   |          2 |              nan |             nan    |
| Static (bo)                           |       6.83 |             26   |          2.65 |                1.53 |           1.68 |         25.6   |          0 |              nan |             nan    |
| Library (bo)                          |       7.33 |             27   |          7.15 |                1.48 |           1.85 |          2.14  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       7.19 |             26.9 |          6.24 |                1.49 |           1.68 |          0.288 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       7.84 |             26.8 |         12.1  |                1.48 |           2.45 |         55.5   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       7.86 |             30.1 |          2.84 |                1.51 |           1.8  |          3.42  |        nan |                2 |               4.58 |
| Library + online update (bo)          |       7.54 |             27.9 |          7.29 |                1.48 |           1.86 |          2.05  |        nan |                2 |               4.53 |
| Raw GPS                               |      13.3  |             25.8 |         44.1  |                1.49 |           1.6  |        nan     |        nan |              nan |               4.43 |
| Baseline THETA0                       |       6.6  |             24.9 |          2.87 |                1.49 |           1.82 |          4.64  |          0 |              nan |               4.58 |
| Sage-Husa (adaptive R)                |     787    |            898   |        760    |              852    |         777    |         27.9   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       6.66 |             25.2 |          1.99 |                1.49 |           1.9  |          2.24  |         47 |              nan |             nan    |
| Static (llm)                          |      14.5  |             28.4 |         46.8  |                3.16 |           3.2  |         15     |          0 |              nan |             nan    |
| Library (llm)                         |       7.11 |             26.6 |          4.21 |                1.49 |           2.02 |          2.84  |          4 |              nan |             nan    |
| Library, true condition (llm)         |       7.09 |             26.7 |          4.84 |                1.49 |           1.71 |          0.449 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      22.6  |             45.3 |         73.9  |                1.51 |           2.55 |        110     |          2 |              nan |             nan    |
| Library + online update (llm)         |       7.21 |             27   |          4.31 |                1.49 |           2.08 |          2.69  |        nan |                2 |               4.64 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.7 |                     4.58 |                              1.41 |                0.711 |
