# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      22.9  |             15.9 |         86.1  |                1.46 |           1.85 |         14.5   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.78 |             15.8 |          4.89 |                1.49 |           2.44 |          3.16  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       4.51 |             15.9 |          1.44 |                1.49 |           2.11 |          0.206 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.6  |             15.8 |          4.71 |                1.49 |           2.02 |          3.99  |          0 |              nan |             nan    |
| Static (bo)                           |       4.47 |             16   |          3.11 |                1.49 |           1.82 |          6.37  |          0 |              nan |             nan    |
| Library (bo)                          |       4.94 |             16.1 |          5.25 |                1.62 |           2.6  |          3.31  |          0 |              nan |             nan    |
| Library, true condition (bo)          |       4.54 |             15.8 |          1.99 |                1.58 |           2.25 |          0.202 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.79 |             16.1 |          5.27 |                1.62 |           2.22 |          4.1   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.78 |             15.8 |          4.89 |                1.49 |           2.44 |          3.16  |        nan |                1 |               4.79 |
| Library + online update (bo)          |       4.94 |             16.1 |          5.25 |                1.62 |           2.6  |          3.32  |        nan |                1 |               4.75 |
| Raw GPS                               |      12.3  |             15.8 |         44.1  |                1.49 |           1.68 |        nan     |        nan |              nan |               4.81 |
| Baseline THETA0                       |       4.61 |             15.8 |          3.58 |                1.5  |           2.22 |          2.17  |          0 |              nan |               4.81 |
| Sage-Husa (adaptive R)                |      89.9  |             93.9 |         24.6  |               43.8  |          94.4  |          0.819 |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.61 |             15.8 |          3.58 |                1.5  |           2.22 |          2.17  |          0 |              nan |             nan    |
| Static (llm)                          |       4.46 |             16   |          2.95 |                1.51 |           1.82 |          9.49  |          0 |              nan |             nan    |
| Library (llm)                         |       5.33 |             15.9 |         10.1  |                1.51 |           2.44 |          3.62  |          0 |              nan |             nan    |
| Library, true condition (llm)         |       4.46 |             15.8 |          1.37 |                1.48 |           2.08 |          0.199 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       5    |             15.9 |          8.72 |                1.51 |           2.02 |          4.81  |          0 |              nan |             nan    |
| Library + online update (llm)         |       5.33 |             15.9 |         10.1  |                1.51 |           2.44 |          3.61  |        nan |                1 |               4.81 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.91 |                     4.81 |                             0.772 |                 1.04 |
