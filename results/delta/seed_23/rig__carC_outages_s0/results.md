# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        8.9 |            18.4  |           nan |                2.67 |           5.23 |        nan     |        nan |              nan |              10.1  |
| Baseline THETA0                       |      289   |            11.9  |           596 |                6.17 |           9.48 |          3.76  |          0 |              nan |              10.5  |
| Detector R (no tuning)                |      290   |            10.1  |           599 |                6    |           8.12 |          2.68  |         26 |              nan |             nan    |
| Static (llm)                          |      158   |            12    |           325 |                6.53 |          10.2  |          8.06  |          0 |              nan |             nan    |
| Library (llm)                         |       55.3 |             7.72 |           113 |                4.32 |           6.36 |          1.17  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      102   |             7.49 |           211 |                4.31 |           6.08 |          1.18  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       53   |             9.55 |           109 |                4.33 |           6.37 |          2.25  |          3 |              nan |             nan    |
| Library + online update (llm)         |       60.7 |             7.77 |           125 |                4.34 |           5.91 |          0.973 |        nan |                2 |               9.85 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.71 |                     10.5 |                              14.6 |                 7.53 |
