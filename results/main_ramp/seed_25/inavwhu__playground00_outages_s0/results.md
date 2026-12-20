# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      10.2  |             14   |         36.2  |                1.47 |           1.75 |          8.99  |          0 |              nan |             nan    |
| Library (gwo)                         |      15.2  |             14.1 |         55.1  |                4.95 |           3.78 |          6.87  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       4.59 |             14.6 |          6.39 |                1.48 |           2.32 |          0.351 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      13.7  |             14.1 |         48.8  |                3.37 |           3.74 |          7.26  |          0 |              nan |             nan    |
| Static (bo)                           |       4.57 |             13.7 |          9.38 |                1.43 |           1.82 |         10.5   |          0 |              nan |             nan    |
| Library (bo)                          |      20.3  |             13.9 |         76.2  |                1.49 |           2.22 |         42.1   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       4.32 |             12.7 |          7.9  |                1.49 |           2.17 |          0.414 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      11.9  |             13.9 |         43.2  |                1.46 |           1.75 |        206     |          0 |              nan |             nan    |
| Library + online update (gwo)         |      15.3  |             14.1 |         55.1  |                4.95 |           3.81 |          6.97  |        nan |                1 |               5.21 |
| Library + online update (bo)          |      20.3  |             13.9 |         76.2  |                1.49 |           2.22 |         42.1   |        nan |                1 |               5.12 |
| Raw GPS                               |      12.1  |             13.7 |         44.1  |                1.49 |           1.63 |        nan     |        nan |              nan |               5.1  |
| Baseline THETA0                       |       4.17 |             13.7 |          2    |                1.47 |           2.43 |          2.74  |          0 |              nan |               5.15 |
| Sage-Husa (adaptive R)                |       6.3  |             12.9 |          1.37 |                1.49 |           5.88 |          0.672 |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.17 |             13.7 |          2    |                1.47 |           2.43 |          2.74  |          0 |              nan |             nan    |
| Static (llm)                          |      18.3  |             14   |         68.4  |                1.49 |           1.77 |         15.7   |          0 |              nan |             nan    |
| Library (llm)                         |       4.24 |             13.5 |          1.33 |                1.47 |           2.68 |          2.59  |          0 |              nan |             nan    |
| Library, true condition (llm)         |       3.42 |             11.1 |          3.36 |                1.47 |           1.86 |          0.237 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.08 |             13.5 |          1.27 |                1.48 |           2.37 |          2.79  |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.24 |             13.5 |          1.33 |                1.47 |           2.69 |          2.59  |        nan |                1 |               5.08 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.97 |                     5.15 |                             0.677 |                0.948 |
