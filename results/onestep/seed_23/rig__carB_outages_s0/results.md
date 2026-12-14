# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.78 |            16.9  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |      62.7  |             9.78 |           191 |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Detector R (no tuning)                |      70.8  |             7.49 |           216 |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |      57.5  |            12.6  |           175 |                3.42 |           6.47 |          7.54  |          0 |              nan |             nan    |
| Library (llm)                         |     113    |             6.05 |           344 |                3.2  |           6.37 |          1.03  |          5 |              nan |             nan    |
| Library, true condition (llm)         |     107    |             6.8  |           326 |                2.64 |           6.03 |          1.05  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     183    |            42.8  |           557 |                2.77 |           6.29 |         46.6   |          4 |              nan |             nan    |
| Library + online update (llm)         |     108    |             4.9  |           330 |                3.16 |           6.49 |          0.857 |        nan |                2 |               6.69 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.15 |                     6.82 |                              6.04 |                 7.26 |
