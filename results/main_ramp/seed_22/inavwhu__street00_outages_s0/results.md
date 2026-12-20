# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      22.5  |            15.3  |         83.6  |               0.938 |           1.36 |         22.9   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.56 |            15.4  |          1.94 |               0.882 |           1.99 |          8.69  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       4.01 |            13.3  |          1.95 |               0.882 |           1.85 |          0.308 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      23.7  |            15.4  |         88.6  |               1.38  |           1.5  |         13.8   |          0 |              nan |             nan    |
| Static (bo)                           |       5.31 |            15.3  |         11.9  |               0.9   |           1.29 |         62.6   |          0 |              nan |             nan    |
| Library (bo)                          |       6.05 |            15.3  |         15.4  |               0.887 |           1.91 |         17.8   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       2.76 |             8.46 |          2.87 |               0.886 |           1.49 |          0.344 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       7.94 |            15.3  |         25.3  |               0.891 |           1.36 |         37     |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.56 |            15.4  |          1.94 |               0.882 |           1.99 |          8.69  |        nan |                1 |               4.56 |
| Library + online update (bo)          |       6.05 |            15.3  |         15.4  |               0.887 |           1.91 |         17.8   |        nan |                1 |               4.56 |
| Raw GPS                               |      12.4  |            15.1  |         44.1  |               0.866 |           1.24 |        nan     |        nan |              nan |               4.62 |
| Baseline THETA0                       |       4.65 |            15.3  |          2.09 |               0.891 |           2.31 |          2.05  |          0 |              nan |               4.3  |
| Sage-Husa (adaptive R)                |     179    |            15.4  |        197    |             163     |         186    |         11.9   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.65 |            15.3  |          2.09 |               0.891 |           2.31 |          2.05  |          0 |              nan |             nan    |
| Static (llm)                          |      24.3  |            15.3  |         90.8  |               0.954 |           1.38 |         23.9   |          0 |              nan |             nan    |
| Library (llm)                         |      24.1  |            15.3  |         89.8  |               0.999 |           1.97 |         27.4   |          0 |              nan |             nan    |
| Library, true condition (llm)         |       3.59 |            11.7  |          2.05 |               0.893 |           1.77 |          0.517 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      24    |            15.3  |         89.7  |               0.993 |           1.38 |         48.8   |          0 |              nan |             nan    |
| Library + online update (llm)         |      24.1  |            15.3  |         89.8  |               0.999 |           1.97 |         27.4   |        nan |                1 |               4.58 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.75 |                      4.3 |                              1.28 |                 1.03 |
