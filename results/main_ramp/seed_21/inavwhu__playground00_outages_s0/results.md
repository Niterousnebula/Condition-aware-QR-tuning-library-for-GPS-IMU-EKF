# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      12.5  |             14.7 |         45.2  |                1.88 |           2.16 |         20.8   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.69 |             15   |          6.29 |                1.48 |           2.38 |          1.44  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       4.72 |             15.5 |          6.54 |                1.49 |           2.14 |          0.155 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.58 |             15   |          6.26 |                1.48 |           2.11 |          1.93  |          0 |              nan |             nan    |
| Static (bo)                           |      12.7  |             14.6 |         45.7  |                2.7  |           2.22 |         17.6   |          0 |              nan |             nan    |
| Library (bo)                          |       4.35 |             14.6 |          3.71 |                1.49 |           2.21 |          5.36  |          0 |              nan |             nan    |
| Library, true condition (bo)          |       3.93 |             12.9 |          3.42 |                1.49 |           2.12 |          0.223 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      26.7  |             14.6 |        101    |                1.5  |           1.83 |         32.2   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.69 |             15   |          6.29 |                1.48 |           2.38 |          1.44  |        nan |                1 |               5.24 |
| Library + online update (bo)          |       4.35 |             14.6 |          3.71 |                1.49 |           2.21 |          5.36  |        nan |                1 |               5.16 |
| Raw GPS                               |      12.2  |             14.4 |         44.1  |                1.49 |           1.64 |        nan     |        nan |              nan |               5.14 |
| Baseline THETA0                       |       4.28 |             14.6 |          2.68 |                1.44 |           2.2  |          2.76  |          0 |              nan |               5.2  |
| Sage-Husa (adaptive R)                |       5.32 |             12.3 |          1.45 |                1.49 |           4.69 |          0.458 |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.28 |             14.6 |          2.68 |                1.44 |           2.2  |          2.76  |          0 |              nan |             nan    |
| Static (llm)                          |       4.84 |             14.6 |         10    |                1.5  |           1.8  |        130     |          0 |              nan |             nan    |
| Library (llm)                         |       4.36 |             14.6 |          3.58 |                1.49 |           2.25 |         15.5   |          0 |              nan |             nan    |
| Library, true condition (llm)         |       4.48 |             15.1 |          4.45 |                1.49 |           2.18 |          0.247 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      32.5  |             14.6 |        123    |                1.49 |           1.81 |         37.4   |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.36 |             14.6 |          3.58 |                1.49 |           2.25 |         15.5   |        nan |                1 |               5.16 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.97 |                      5.2 |                             0.732 |                0.919 |
