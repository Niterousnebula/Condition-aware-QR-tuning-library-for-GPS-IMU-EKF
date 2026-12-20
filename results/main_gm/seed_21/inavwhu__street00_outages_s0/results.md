# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.58 |             8.42 |          1.41 |               0.899 |           1.27 |         3.53   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.62 |             7.93 |          3.38 |               0.869 |           1.33 |         0.538  |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       2.61 |             7.91 |          3.45 |               0.868 |           1.3  |         0.0988 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      12    |             8.58 |         43.6  |               3.65  |           2.95 |         5.71   |          2 |              nan |             nan    |
| Static (bo)                           |       2.74 |             8.78 |          2.67 |               0.878 |           1.3  |         1.63   |          0 |              nan |             nan    |
| Library (bo)                          |       2.55 |             8    |          2.34 |               0.903 |           1.31 |         0.281  |          6 |              nan |             nan    |
| Library, true condition (bo)          |       2.44 |             7.65 |          2.2  |               0.903 |           1.27 |         0.0456 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       2.57 |             8.13 |          2.52 |               0.903 |           1.27 |         0.885  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       2.6  |             7.88 |          3.39 |               0.869 |           1.31 |         0.519  |        nan |                1 |               4.85 |
| Library + online update (bo)          |       2.55 |             8.01 |          2.33 |               0.903 |           1.31 |         0.271  |        nan |                1 |               4.76 |
| Raw GPS                               |      11.9  |             8.48 |         44.1  |               0.866 |           1.21 |       nan      |        nan |              nan |               4.88 |
| Baseline THETA0                       |       2.65 |             8.18 |          2.22 |               0.891 |           1.47 |         1.42   |          0 |              nan |               5.01 |
| Sage-Husa (adaptive R)                |       3.39 |            11.1  |          1.95 |               0.888 |           1.68 |         1.47   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       2.69 |             8.57 |          2.24 |               0.891 |           1.36 |         0.944  |         51 |              nan |             nan    |
| Static (llm)                          |       2.8  |             9.02 |          2.46 |               0.866 |           1.34 |         2.06   |          0 |              nan |             nan    |
| Library (llm)                         |       2.57 |             8.17 |          2.09 |               0.871 |           1.31 |         0.383  |          6 |              nan |             nan    |
| Library, true condition (llm)         |       2.48 |             7.86 |          1.9  |               0.871 |           1.29 |         0.0669 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       2.7  |             8.59 |          2.54 |               0.87  |           1.32 |         1.64   |          2 |              nan |             nan    |
| Library + online update (llm)         |       2.56 |             8.16 |          2.09 |               0.871 |           1.3  |         0.368  |        nan |                1 |               5    |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.86 |                     5.01 |                              6.52 |                0.795 |
