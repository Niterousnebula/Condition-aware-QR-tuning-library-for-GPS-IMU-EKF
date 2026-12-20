# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       38.6 |             8.21 |          78.7 |                5.49 |           6.76 |          3.83  |          0 |              nan |             nan    |
| Library (gwo)                         |       81   |            10.2  |         167   |                4.45 |           5.91 |          0.524 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       96.6 |             8.61 |         199   |                4.48 |           6.21 |          0.487 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      103   |             9.91 |         213   |                4.53 |           5.82 |          0.892 |          4 |              nan |             nan    |
| Static (bo)                           |      158   |            10.6  |         326   |                4.25 |           5.86 |        221     |          0 |              nan |             nan    |
| Library (bo)                          |       92.1 |             9.44 |         190   |                4.71 |           6.29 |          2.05  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       87.3 |             8.98 |         180   |                4.65 |           6.81 |          2.08  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       95   |             9.74 |         196   |                4.71 |           5.98 |          4.35  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       79.5 |            10    |         164   |                4.45 |           5.91 |          0.499 |        nan |                2 |               9.64 |
| Library + online update (bo)          |       91.8 |             9.29 |         189   |                4.7  |           6.28 |          2.02  |        nan |                2 |               9.52 |
| Raw GPS                               |      138   |            11.1  |         285   |                2.67 |           5.3  |        nan     |        nan |              nan |              10    |
| Baseline THETA0                       |      287   |            10.3  |         591   |                5.65 |           9.41 |          3.09  |          0 |              nan |              11    |
| Sage-Husa (adaptive R)                |      228   |            17.6  |         463   |               39.5  |          49.8  |          1.05  |          0 |              nan |             nan    |
| Detector R (no tuning)                |      288   |            10.4  |         594   |                5.69 |           8.41 |          2.77  |         17 |              nan |             nan    |
| Static (llm)                          |      129   |             8.07 |         266   |                5.5  |           6.77 |          0.377 |          0 |              nan |             nan    |
| Library (llm)                         |      259   |             9.33 |         535   |                6.34 |           7.81 |         11.2   |          4 |              nan |             nan    |
| Library, true condition (llm)         |      307   |            13.9  |         632   |                6.4  |           8.42 |          9.83  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      248   |             7.99 |         510   |                6.35 |           7.98 |         12.4   |          4 |              nan |             nan    |
| Library + online update (llm)         |      265   |             9.71 |         546   |                6.35 |           7.6  |         11.1   |        nan |                2 |              12.2  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.91 |                       11 |                              13.4 |                 7.53 |
