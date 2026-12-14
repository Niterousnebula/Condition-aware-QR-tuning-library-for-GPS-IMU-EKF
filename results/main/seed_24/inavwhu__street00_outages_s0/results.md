# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.71 |             7.83 |         4.06  |               1.14  |           1.43 |          8.52  |          0 |              nan |             nan    |
| Library (gwo)                         |       2.01 |             5.76 |         1.23  |               0.899 |           1.35 |          0.319 |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       1.92 |             5.58 |         1.23  |               0.9   |           1.24 |          0.335 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       5.77 |            19.9  |         1.75  |               0.904 |           2.24 |          7.64  |          4 |              nan |             nan    |
| Static (bo)                           |       3.82 |             7.03 |        11.3   |               1.47  |           1.58 |          2.08  |          0 |              nan |             nan    |
| Library (bo)                          |       1.94 |             4.16 |         3.95  |               0.906 |           1.3  |          0.603 |          6 |              nan |             nan    |
| Library, true condition (bo)          |       1.94 |             4.2  |         4.17  |               0.905 |           1.23 |          0.623 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      16.6  |            56.7  |        16.3   |               0.913 |           5.25 |        155     |          4 |              nan |             nan    |
| Library + online update (gwo)         |       1.76 |             4.67 |         1.23  |               0.9   |           1.28 |          0.184 |        nan |                2 |               1.73 |
| Library + online update (bo)          |       1.92 |             3.93 |         4.12  |               0.906 |           1.28 |          0.462 |        nan |                2 |               1.63 |
| Raw GPS                               |       4.54 |            15.8  |       nan     |               0.866 |           1.2  |        nan     |        nan |              nan |               5.04 |
| Baseline THETA0                       |       2.73 |             8.91 |         2.25  |               0.891 |           1.24 |          7.99  |          0 |              nan |               2.46 |
| Detector R (no tuning)                |       2.12 |             6.15 |         2.25  |               0.891 |           1.28 |          0.278 |         65 |              nan |             nan    |
| Static (llm)                          |       2.55 |             8.16 |         0.645 |               1.12  |           1.39 |          3.72  |          0 |              nan |             nan    |
| Library (llm)                         |       2.07 |             6.11 |         1.71  |               0.889 |           1.27 |          0.295 |          6 |              nan |             nan    |
| Library, true condition (llm)         |       2.05 |             6.12 |         1.71  |               0.889 |           1.23 |          0.311 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       6.77 |            23    |         1.64  |               0.889 |           2.91 |          8.11  |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.77 |             4.67 |         1.71  |               0.889 |           1.26 |          0.153 |        nan |                2 |               1.85 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.14 |                     2.46 |                              2.55 |                0.817 |
