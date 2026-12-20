# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       32   |             13.6 |          92.4 |                3.12 |           4.58 |          3.98  |          0 |              nan |             nan    |
| Library (gwo)                         |       54.5 |             11.4 |         160   |                2.86 |           5.2  |          0.933 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       51.9 |             11.3 |         152   |                2.88 |           5.2  |          0.814 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       68.6 |             12.4 |         201   |                2.99 |           5.02 |          1.06  |          4 |              nan |             nan    |
| Static (bo)                           |       53   |             11.9 |         155   |                2.94 |           5.45 |          8.57  |          0 |              nan |             nan    |
| Library (bo)                          |      145   |             14.1 |         428   |                2.86 |           9.46 |         34.7   |          4 |              nan |             nan    |
| Library, true condition (bo)          |       92.9 |             15.2 |         272   |                2.86 |           9.36 |         28.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      143   |             12.9 |         420   |                2.88 |           8.03 |         43.5   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       54.1 |             11.4 |         158   |                2.87 |           5.19 |          0.937 |        nan |                2 |               5.41 |
| Library + online update (bo)          |      144   |             14.1 |         424   |                2.84 |           9.26 |         33.4   |        nan |                2 |               5.76 |
| Raw GPS                               |      131   |             12.9 |         385   |                3.93 |           4.24 |        nan     |        nan |              nan |               6.37 |
| Baseline THETA0                       |      177   |             11.5 |         521   |                4.76 |           6.99 |          2.77  |          0 |              nan |               7.28 |
| Sage-Husa (adaptive R)                |      182   |             22.5 |         526   |               68    |          30.6  |          0.334 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      175   |             11.3 |         516   |                4.79 |           6.98 |          2.73  |         17 |              nan |             nan    |
| Static (llm)                          |       58.7 |             11.9 |         172   |                3.02 |           5.41 |         31.6   |          0 |              nan |             nan    |
| Library (llm)                         |      102   |             12.5 |         301   |                2.72 |           9.14 |         26.4   |          4 |              nan |             nan    |
| Library, true condition (llm)         |       31.5 |             15.8 |          88.8 |                2.83 |           8.28 |         21.9   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      107   |             11.7 |         315   |                2.72 |           8.18 |         28.6   |          4 |              nan |             nan    |
| Library + online update (llm)         |      106   |             12.4 |         310   |                2.72 |           9.1  |         26.2   |        nan |                2 |               4.66 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.41 |                     7.28 |                               6.8 |                 10.1 |
