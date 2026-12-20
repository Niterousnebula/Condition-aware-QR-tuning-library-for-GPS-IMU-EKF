# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       3.74 |             12.6 |          4.02 |                1.49 |           1.73 |          1.89  |          0 |              nan |             nan    |
| Library (gwo)                         |       3.92 |             11.9 |          7.04 |                1.49 |           1.84 |          0.667 |         12 |              nan |             nan    |
| Library, true condition (gwo)         |       3.85 |             11.7 |          7.11 |                1.49 |           1.71 |          0.175 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.09 |             12.6 |          7.3  |                1.49 |           1.79 |          1.37  |          0 |              nan |             nan    |
| Static (bo)                           |       3.74 |             12.6 |          4.17 |                1.5  |           1.73 |          0.821 |          0 |              nan |             nan    |
| Library (bo)                          |       3.82 |             11.9 |          6.09 |                1.5  |           1.84 |          0.473 |         12 |              nan |             nan    |
| Library, true condition (bo)          |       3.81 |             12.1 |          6.05 |                1.49 |           1.72 |          0.177 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       3.94 |             12.6 |          6.32 |                1.5  |           1.74 |          1.13  |          0 |              nan |             nan    |
| Library + online update (gwo)         |       3.91 |             11.9 |          7.03 |                1.49 |           1.8  |          0.63  |        nan |                1 |               3.74 |
| Library + online update (bo)          |       3.83 |             12   |          6.09 |                1.5  |           1.82 |          0.449 |        nan |                1 |               3.71 |
| Raw GPS                               |      12    |             12.9 |         44.1  |                1.49 |           1.59 |        nan     |        nan |              nan |               3.77 |
| Baseline THETA0                       |       5.24 |             13   |         14    |                1.59 |           1.99 |          2.96  |          0 |              nan |               3.75 |
| Sage-Husa (adaptive R)                |     292    |            429   |        336    |              328    |         272    |          7.45  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.33 |             14.1 |          6.5  |                1.53 |           1.91 |          1.34  |         43 |              nan |             nan    |
| Static (llm)                          |       3.86 |             13.2 |          2.23 |                1.5  |           1.95 |          2.14  |          0 |              nan |             nan    |
| Library (llm)                         |       4.94 |             14   |         11.2  |                1.49 |           1.91 |          1.85  |         12 |              nan |             nan    |
| Library, true condition (llm)         |       4.47 |             11.8 |         11.2  |                1.49 |           1.66 |          0.472 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      24.9  |             13.2 |         94.2  |                1.48 |           1.71 |        315     |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.94 |             14   |         11.2  |                1.49 |           1.92 |          1.77  |        nan |                1 |               3.84 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.47 |                     3.75 |                              2.34 |                0.766 |
