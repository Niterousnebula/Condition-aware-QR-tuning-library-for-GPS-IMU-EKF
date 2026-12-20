# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       4.79 |             16.7 |          4.97 |                1.51 |           1.94 |         15.4   |          0 |              nan |             nan    |
| Library (gwo)                         |      24.8  |             15.9 |         93.6  |                1.47 |           2.14 |          1.97  |          8 |              nan |             nan    |
| Library, true condition (gwo)         |       4.97 |             16.8 |          6    |                1.49 |           2.18 |          0.194 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      12.8  |             18.1 |         45.4  |                2.03 |           2.07 |         34.6   |          2 |              nan |             nan    |
| Static (bo)                           |       5.38 |             16.7 |         10.8  |                1.5  |           1.82 |         16.5   |          0 |              nan |             nan    |
| Library (bo)                          |       5.1  |             18.3 |          1.92 |                1.49 |           2.19 |          2.25  |          8 |              nan |             nan    |
| Library, true condition (bo)          |       4.54 |             15.5 |          4.09 |                1.49 |           2.14 |          0.598 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      29.8  |             20.7 |        112    |                1.52 |           1.8  |        448     |          2 |              nan |             nan    |
| Library + online update (gwo)         |      24.8  |             15.5 |         93.6  |                1.47 |           1.67 |          1.74  |        nan |                1 |               4.05 |
| Library + online update (bo)          |       5.14 |             18.4 |          1.93 |                1.49 |           2.24 |          2.22  |        nan |                1 |               3.9  |
| Raw GPS                               |      12.3  |             16.4 |         44.1  |                1.49 |           1.68 |        nan     |        nan |              nan |               3.9  |
| Baseline THETA0                       |       5.74 |             16.6 |         13    |                1.56 |           2.08 |          3.14  |          0 |              nan |               3.77 |
| Sage-Husa (adaptive R)                |       5.05 |             14.5 |          5.26 |                1.48 |           3.47 |          2.3   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       5.42 |             17.6 |          8.58 |                1.54 |           2.3  |          1.59  |         46 |              nan |             nan    |
| Static (llm)                          |       4.9  |             16.8 |          6.54 |                1.51 |           1.86 |         18.2   |          0 |              nan |             nan    |
| Library (llm)                         |       5.32 |             18.3 |          5.93 |                1.49 |           2.27 |          3.57  |          8 |              nan |             nan    |
| Library, true condition (llm)         |       4.83 |             16.3 |          6.11 |                1.49 |           2.06 |          0.537 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       5.38 |             19.8 |          3.3  |                1.5  |           1.8  |        355     |          2 |              nan |             nan    |
| Library + online update (llm)         |       5.35 |             18.4 |          5.93 |                1.49 |           2.31 |          3.54  |        nan |                1 |               4    |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.52 |                     3.77 |                              2.05 |                0.866 |
