# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       44.5 |             12   |           130 |                3.18 |           4.86 |          3.29  |          0 |              nan |             nan    |
| Library (gwo)                         |       53.8 |             12   |           157 |                2.94 |           6.07 |          0.68  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       57.9 |             11.5 |           169 |                2.98 |           5.58 |          0.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       54.2 |             10   |           159 |                3.13 |           6    |          1.25  |          4 |              nan |             nan    |
| Static (bo)                           |       73.6 |             12   |           216 |                3.1  |           4.88 |         14.9   |          0 |              nan |             nan    |
| Library (bo)                          |      105   |             13.7 |           308 |                2.82 |          11.2  |          1.2   |          2 |              nan |             nan    |
| Library, true condition (bo)          |       50.8 |             13   |           147 |                2.94 |          10.9  |          1.18  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      114   |             13.4 |           335 |                2.87 |          11.2  |          2.03  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       53.6 |             12.4 |           157 |                2.96 |           6.51 |          0.603 |        nan |                2 |               7.09 |
| Library + online update (bo)          |       69.4 |             13.8 |           202 |                2.91 |          11    |          1.22  |        nan |                2 |               7.61 |
| Raw GPS                               |      131   |             14.3 |           385 |                3.93 |           4.26 |        nan     |        nan |              nan |               7.76 |
| Baseline THETA0                       |      177   |             11.3 |           522 |                4.74 |           7.2  |          3.7   |          0 |              nan |               8.77 |
| Sage-Husa (adaptive R)                |      182   |             23   |           526 |               69.1  |          30.6  |          0.341 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      174   |             10.6 |           512 |                4.78 |           7.72 |          2.77  |         46 |              nan |             nan    |
| Static (llm)                          |       81.7 |             10.8 |           240 |                3.11 |           5.13 |         11.7   |          0 |              nan |             nan    |
| Library (llm)                         |       59   |             12.2 |           173 |                3.06 |           5.88 |          0.928 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       75.1 |             11.5 |           221 |                3.12 |           5.51 |          0.958 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       88.4 |             10.5 |           260 |                3.13 |           5.54 |          3.07  |          2 |              nan |             nan    |
| Library + online update (llm)         |       56.6 |             12.5 |           166 |                3.05 |           6.03 |          0.843 |        nan |                2 |               6.83 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.74 |                     8.77 |                              8.18 |                 10.1 |
