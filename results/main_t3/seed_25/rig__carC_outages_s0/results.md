# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       31.9 |             7.9  |          64.3 |                6.01 |           8.4  |          0.621 |          0 |              nan |              nan   |
| Library (gwo)                         |       82.7 |            10    |         170   |                4.73 |           6.48 |          0.654 |          4 |              nan |              nan   |
| Library, true condition (gwo)         |      101   |             9.08 |         207   |                4.77 |           6.68 |          0.699 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |       90.2 |             8.79 |         186   |                4.75 |           6.51 |          1.17  |          4 |              nan |              nan   |
| Static (bo)                           |       25.5 |             8    |          50.7 |                6.06 |           8.3  |          0.689 |          0 |              nan |              nan   |
| Library (bo)                          |       58.6 |             9.6  |         120   |                4.76 |           6.45 |          1.24  |          4 |              nan |              nan   |
| Library, true condition (bo)          |      102   |             9.38 |         209   |                4.82 |           6.86 |          1.36  |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |       66.9 |             8.84 |         137   |                4.76 |           6.4  |          2.3   |          4 |              nan |              nan   |
| Library + online update (gwo)         |       69.5 |             9.89 |         143   |                4.7  |           6.47 |          0.612 |        nan |                2 |               10.7 |
| Library + online update (bo)          |       47.7 |             9.24 |          97.7 |                4.75 |           6.44 |          1.23  |        nan |                2 |               10.3 |
| Raw GPS                               |      138   |            11.9  |         285   |                2.67 |           5.36 |        nan     |        nan |              nan |               10.5 |
| Baseline THETA0                       |      294   |             9.42 |         605   |                5.78 |           9.36 |          2.88  |          0 |              nan |               11.3 |
| Sage-Husa (adaptive R)                |      219   |            17.4  |         442   |               41.8  |          58.6  |          0.824 |          0 |              nan |              nan   |
| Detector R (no tuning)                |      292   |             9.37 |         602   |                5.78 |           9.13 |          2.6   |         22 |              nan |              nan   |
| Static (llm)                          |      130   |             8.36 |         269   |                5.55 |           8.04 |         36.2   |          0 |              nan |              nan   |
| Library (llm)                         |      217   |             9.88 |         448   |                7.46 |           9.18 |          3.37  |          4 |              nan |              nan   |
| Library, true condition (llm)         |      280   |             9.52 |         577   |                7.33 |          10.1  |          3.79  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      213   |             8.6  |         438   |                7.45 |           9.2  |          3.39  |          4 |              nan |              nan   |
| Library + online update (llm)         |      218   |            10    |         449   |                7.46 |           9.23 |          3.33  |        nan |                2 |               10.8 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.06 |                     11.3 |                              12.1 |                 7.53 |
