# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.39 |            19.2  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |      61    |            11.3  |           185 |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Detector R (no tuning)                |      63.6  |            15    |           193 |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |      61    |            12.9  |           185 |                3.57 |           6.6  |         46.4   |          0 |              nan |             nan    |
| Library (llm)                         |     133    |            10.7  |           407 |                6.58 |           8.39 |          5.74  |          4 |              nan |             nan    |
| Library, true condition (llm)         |     121    |             9.86 |           369 |                6.94 |           9.13 |          6.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     134    |            11.7  |           410 |                6.61 |           8.27 |          6.67  |          4 |              nan |             nan    |
| Library + online update (llm)         |     136    |            16.4  |           415 |                6.6  |           8.59 |          5.21  |        nan |                2 |               7.66 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.99 |                     6.32 |                              8.04 |                 7.21 |
