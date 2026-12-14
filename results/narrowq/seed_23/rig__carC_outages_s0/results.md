# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        8.9 |            18.4  |           nan |                2.67 |           5.23 |         nan    |        nan |              nan |               10.1 |
| Baseline THETA0                       |      289   |            11.9  |           596 |                6.17 |           9.48 |           3.76 |          0 |              nan |               10.5 |
| Detector R (no tuning)                |      290   |            10.1  |           599 |                6    |           8.12 |           2.68 |         26 |              nan |              nan   |
| Static (llm)                          |      161   |             7.86 |           331 |                6.79 |           8.53 |          13.4  |          0 |              nan |              nan   |
| Library (llm)                         |       85.4 |            12.6  |           175 |                4.1  |           7.92 |          26.1  |          3 |              nan |              nan   |
| Library, true condition (llm)         |      196   |            12.5  |           403 |                4.06 |           9.24 |          27.7  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |       76.9 |            10.8  |           158 |                4.22 |           6.56 |         104    |          3 |              nan |              nan   |
| Library + online update (llm)         |       84.9 |            14.8  |           174 |                4.1  |           8.27 |          25.7  |        nan |                2 |               11.5 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.71 |                     10.5 |                              14.6 |                 7.53 |
