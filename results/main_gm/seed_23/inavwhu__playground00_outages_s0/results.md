# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.97 |            10    |          3.37 |                1.51 |           1.33 |          7.76  |          0 |              nan |             nan    |
| Library (gwo)                         |      13.1  |            11.4  |         47.9  |                2.76 |           3.16 |          2.79  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |      26.4  |            15.2  |         99.7  |                1.25 |           1.79 |          0.494 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       3.87 |            10.9  |          8.43 |                1.45 |           1.7  |          1.1   |          2 |              nan |             nan    |
| Static (bo)                           |       3.16 |            10.1  |          5.23 |                1.47 |           1.32 |         10.3   |          0 |              nan |             nan    |
| Library (bo)                          |      13.2  |            11.1  |         47.8  |                2.87 |           3.49 |          1.24  |          2 |              nan |             nan    |
| Library, true condition (bo)          |      14    |            13.4  |         50.5  |                2.87 |           3.5  |          1.18  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       3.71 |            10.6  |          7.72 |                1.47 |           1.72 |          0.468 |          2 |              nan |             nan    |
| Library + online update (gwo)         |      13.2  |            11.8  |         47.9  |                2.75 |           3.16 |          2.83  |        nan |                2 |               3.65 |
| Library + online update (bo)          |      13.8  |            11.2  |         50.3  |                2.94 |           3.52 |          1.23  |        nan |                2 |               3.69 |
| Raw GPS                               |      11.8  |             9.69 |         44.1  |                1.49 |           1.36 |        nan     |        nan |              nan |               3.61 |
| Baseline THETA0                       |       3.33 |            11.6  |          3.05 |                1.45 |           1.46 |          2.85  |          0 |              nan |               3.9  |
| Sage-Husa (adaptive R)                |     206    |           326    |        286    |              229    |         183    |         17.7   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.64 |            14.9  |          8.98 |                1.41 |           1.43 |          1.66  |         48 |              nan |             nan    |
| Static (llm)                          |       3.51 |            10.7  |          6.83 |                1.45 |           1.41 |          9.89  |          0 |              nan |             nan    |
| Library (llm)                         |       2.89 |             9.94 |          1.78 |                1.49 |           1.42 |          0.619 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       1.96 |             5.48 |          2.13 |                1.49 |           1.35 |          0.107 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.41 |            11.9  |          3.66 |                1.46 |           1.34 |          1.18  |          2 |              nan |             nan    |
| Library + online update (llm)         |       2.93 |             9.97 |          2.5  |                1.49 |           1.42 |          0.562 |        nan |                2 |               3.73 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.54 |                      3.9 |                              3.23 |                0.832 |
