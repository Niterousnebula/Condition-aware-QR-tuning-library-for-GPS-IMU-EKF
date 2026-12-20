# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      19.8  |             16   |         74.1  |                1.49 |           1.76 |         18.5   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.7  |             15.9 |          3.41 |                1.52 |           2.45 |          7.71  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       3.34 |             10.9 |          2.6  |                1.51 |           1.88 |          0.312 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.53 |             15.9 |          3.43 |                1.52 |           2.02 |          9.79  |          0 |              nan |             nan    |
| Static (bo)                           |       4.45 |             15.9 |          3.21 |                1.49 |           1.76 |         12.9   |          0 |              nan |             nan    |
| Library (bo)                          |       4.6  |             15.8 |          2.42 |                1.51 |           2.35 |         20.9   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       3.41 |             11.5 |          1.24 |                1.49 |           1.88 |          0.296 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.49 |             15.8 |          3.84 |                1.51 |           1.89 |         65.1   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.7  |             15.9 |          3.41 |                1.52 |           2.45 |          7.71  |        nan |                1 |               4.77 |
| Library + online update (bo)          |       4.6  |             15.8 |          2.42 |                1.51 |           2.35 |         20.9   |        nan |                1 |               4.79 |
| Raw GPS                               |      12.3  |             15.8 |         44.1  |                1.49 |           1.68 |        nan     |        nan |              nan |               4.85 |
| Baseline THETA0                       |       4.64 |             15.8 |          2.72 |                1.45 |           2.39 |          2.66  |          0 |              nan |               4.81 |
| Sage-Husa (adaptive R)                |     284    |             15.4 |        444    |              406    |         272    |         13.8   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.64 |             15.8 |          2.72 |                1.45 |           2.39 |          2.66  |          0 |              nan |             nan    |
| Static (llm)                          |       4.49 |             16   |          3.94 |                1.49 |           1.75 |         11.4   |          0 |              nan |             nan    |
| Library (llm)                         |       5.06 |             15.8 |          8.19 |                1.49 |           2.42 |          6.78  |          0 |              nan |             nan    |
| Library, true condition (llm)         |       3.53 |             11.4 |          3.62 |                1.49 |           1.9  |          0.289 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.89 |             15.8 |          8.13 |                1.5  |           1.98 |          8.53  |          0 |              nan |             nan    |
| Library + online update (llm)         |       5.06 |             15.8 |          8.19 |                1.49 |           2.42 |          6.78  |        nan |                1 |               4.79 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.91 |                     4.81 |                              0.71 |                 1.04 |
