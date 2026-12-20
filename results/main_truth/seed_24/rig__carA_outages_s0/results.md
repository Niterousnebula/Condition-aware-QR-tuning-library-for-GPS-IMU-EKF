# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       74   |             14   |           217 |                3.34 |           4.78 |          5.63  |          0 |              nan |             nan    |
| Library (gwo)                         |       50.1 |             12.4 |           146 |                3    |           6.63 |          0.725 |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       50.6 |             12.2 |           148 |                3    |           6.11 |          0.742 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       40.5 |             13   |           117 |                2.98 |           6.7  |          0.923 |          3 |              nan |             nan    |
| Static (bo)                           |       86.1 |             10.5 |           253 |                2.94 |           6.35 |         69.5   |          0 |              nan |             nan    |
| Library (bo)                          |      132   |             12.7 |           387 |                2.85 |          11    |          0.785 |          2 |              nan |             nan    |
| Library, true condition (bo)          |       65.9 |             12.3 |           192 |                2.9  |          10.9  |          0.632 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      115   |             12.8 |           336 |                2.86 |          11.1  |          2.04  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       50.4 |             13.3 |           147 |                3.01 |           6.55 |          0.633 |        nan |                2 |               6.64 |
| Library + online update (bo)          |      123   |             13.3 |           363 |                2.96 |          10.2  |          0.805 |        nan |                2 |               4.81 |
| Raw GPS                               |      131   |             15   |           385 |                3.93 |           4.24 |        nan     |        nan |              nan |               8.4  |
| Baseline THETA0                       |      127   |             11.2 |           372 |                5.13 |           7.15 |          3.19  |          0 |              nan |               8.96 |
| Sage-Husa (adaptive R)                |      184   |             22.7 |           531 |               69.6  |          30.7  |          0.341 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      148   |             15.1 |           434 |                4.98 |           7.59 |          2.53  |         45 |              nan |             nan    |
| Static (llm)                          |      129   |             10.4 |           379 |                3.7  |           7.21 |          3.68  |          0 |              nan |             nan    |
| Library (llm)                         |       45.6 |             11.9 |           131 |                7.06 |          11.2  |          0.698 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       52.3 |             11.8 |           150 |                7.75 |          13.3  |          0.632 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       45.4 |             11.8 |           130 |                7.55 |          11.2  |          1.48  |          3 |              nan |             nan    |
| Library + online update (llm)         |       45.2 |             12.7 |           129 |                7.1  |          11.4  |          0.687 |        nan |                2 |               7.04 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.81 |                     8.96 |                              7.01 |                 10.1 |
