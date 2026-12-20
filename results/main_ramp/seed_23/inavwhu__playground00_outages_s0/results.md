# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      13    |             16.1 |         46.7  |                2.32 |           2.26 |         26     |          0 |              nan |             nan    |
| Library (gwo)                         |      13.6  |             16.1 |         47.9  |                3.18 |           3.62 |          5.55  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       4.96 |             16.6 |          6.16 |                1.49 |           2.21 |          0.172 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      13.6  |             16.1 |         48.3  |                3.11 |           3.39 |          5.97  |          0 |              nan |             nan    |
| Static (bo)                           |       4.48 |             15.9 |          2.49 |                1.45 |           1.97 |          8.71  |          0 |              nan |             nan    |
| Library (bo)                          |      22.3  |             16   |         83.8  |                1.48 |           2.3  |         15.1   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       4.6  |             15.4 |          5.03 |                1.49 |           2.21 |          0.308 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      18    |             16   |         66.8  |                1.47 |           1.75 |         93     |          0 |              nan |             nan    |
| Library + online update (gwo)         |      13.6  |             16.1 |         47.9  |                3.18 |           3.63 |          5.61  |        nan |                1 |               5.11 |
| Library + online update (bo)          |      22.3  |             16   |         83.8  |                1.48 |           2.3  |         15.1   |        nan |                1 |               5.1  |
| Raw GPS                               |      12.3  |             15.8 |         44.1  |                1.49 |           1.68 |        nan     |        nan |              nan |               5.08 |
| Baseline THETA0                       |       4.66 |             16.1 |          1.54 |                1.46 |           2.4  |          2.66  |          0 |              nan |               5.11 |
| Sage-Husa (adaptive R)                |       8.52 |             15.5 |          2.02 |                1.51 |           8.27 |          0.625 |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.66 |             16.1 |          1.54 |                1.46 |           2.4  |          2.66  |          0 |              nan |             nan    |
| Static (llm)                          |       5.34 |             16   |         11.6  |                1.5  |           1.78 |         76     |          0 |              nan |             nan    |
| Library (llm)                         |      13.1  |             16.2 |         45.6  |                2.77 |           3.79 |          7.14  |          0 |              nan |             nan    |
| Library, true condition (llm)         |       4.81 |             16.5 |          4.59 |                1.47 |           2.21 |          0.186 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      13.3  |             16.2 |         46.8  |                2.68 |           3.58 |          7.77  |          0 |              nan |             nan    |
| Library + online update (llm)         |      13.1  |             16.2 |         45.6  |                2.77 |           3.78 |          7.09  |        nan |                1 |               5.12 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.97 |                     5.11 |                             0.644 |                0.962 |
