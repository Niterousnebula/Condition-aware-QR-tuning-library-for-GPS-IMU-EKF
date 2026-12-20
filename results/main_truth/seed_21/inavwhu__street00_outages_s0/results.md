# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       3.04 |             5.03 |          8.75 |               1.68  |           1.55 |          1.48  |          0 |              nan |             nan    |
| Library (gwo)                         |       1.81 |             4.61 |          2.42 |               0.889 |           1.25 |          0.254 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       1.77 |             4.59 |          2.21 |               0.89  |           1.22 |          0.238 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       1.74 |             4.18 |          2.24 |               0.875 |           1.29 |          1.71  |          3 |              nan |             nan    |
| Static (bo)                           |       2.01 |             4.96 |          3.07 |               0.956 |           1.37 |          0.208 |          0 |              nan |             nan    |
| Library (bo)                          |       1.66 |             4.01 |          2.11 |               0.901 |           1.23 |          0.109 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       1.69 |             4.21 |          2.11 |               0.902 |           1.22 |          0.108 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       2.42 |             7.62 |          2.08 |               0.901 |           1.25 |          1.14  |          3 |              nan |             nan    |
| Library + online update (gwo)         |       1.54 |             2.97 |          2.66 |               0.886 |           1.22 |          0.143 |        nan |                2 |               2.34 |
| Library + online update (bo)          |       1.61 |             3.73 |          2.11 |               0.901 |           1.23 |          0.069 |        nan |                2 |               2.27 |
| Raw GPS                               |      12.1  |            12.3  |         44.1  |               0.866 |           1.2  |        nan     |        nan |              nan |               5.2  |
| Baseline THETA0                       |       1.95 |             5.42 |          2.27 |               0.892 |           1.24 |          5.85  |          0 |              nan |               2.59 |
| Sage-Husa (adaptive R)                |      18    |            42    |          3.53 |               1.58  |          15.3  |          2.98  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       1.9  |             5.23 |          2.25 |               0.891 |           1.22 |          0.512 |         63 |              nan |             nan    |
| Static (llm)                          |       1.96 |             5.59 |          1.01 |               1.15  |           1.33 |         12     |          0 |              nan |             nan    |
| Library (llm)                         |       1.76 |             4.65 |          1.89 |               0.894 |           1.23 |          0.256 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.73 |             4.54 |          1.89 |               0.894 |           1.21 |          0.239 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       2.67 |             7.65 |          1.89 |               0.893 |           1.77 |          6.79  |          3 |              nan |             nan    |
| Library + online update (llm)         |       1.64 |             4.08 |          1.89 |               0.894 |           1.22 |          0.167 |        nan |                2 |               2.52 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.15 |                     2.59 |                              3.77 |                0.791 |
