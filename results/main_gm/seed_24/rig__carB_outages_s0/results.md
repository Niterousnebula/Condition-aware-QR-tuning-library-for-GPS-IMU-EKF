# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       74.1 |             7.99 |    226        |                3    |           6.15 |          1.01  |          0 |              nan |             nan    |
| Library (gwo)                         |      130   |             7.46 |    396        |                7.97 |           8.93 |          3.67  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |      113   |             5.7  |    344        |                8.03 |          10    |          3.34  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      154   |             7.19 |    470        |                7.8  |           9.77 |          4.8   |          4 |              nan |             nan    |
| Static (bo)                           |       15.1 |             9.51 |     42.5      |                2.98 |           5.93 |          3.44  |          0 |              nan |             nan    |
| Library (bo)                          |       80.7 |             8.28 |    246        |                6.86 |           8.71 |         10.8   |          3 |              nan |             nan    |
| Library, true condition (bo)          |       84.1 |             5.74 |    256        |                6.95 |           9.74 |         12.1   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       79.8 |             8.39 |    243        |                6.88 |           8.49 |         16     |          4 |              nan |             nan    |
| Library + online update (gwo)         |      126   |             7.46 |    385        |                8    |           8.95 |          3.61  |        nan |                2 |               6.62 |
| Library + online update (bo)          |       80.2 |             8.31 |    244        |                6.94 |           8.84 |         11.1   |        nan |                2 |               6.98 |
| Raw GPS                               |       93.8 |             7.61 |    287        |                2.56 |           5.8  |        nan     |        nan |              nan |               4.02 |
| Baseline THETA0                       |       77.4 |             5.87 |    236        |                4.1  |           7.11 |          0.831 |          0 |              nan |               4.8  |
| Sage-Husa (adaptive R)                |      559   |            22.1  |      1.65e+03 |              423    |          91.6  |          1.4   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       77.4 |             5.86 |    236        |                4.1  |           7.11 |          0.829 |          4 |              nan |             nan    |
| Static (llm)                          |       31.5 |             9.6  |     94.8      |                2.58 |           5.93 |          2.02  |          0 |              nan |             nan    |
| Library (llm)                         |      134   |             8.28 |    408        |                3.42 |           7.91 |          5.69  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      122   |             5.37 |    372        |                3.37 |           8.13 |          5.68  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      122   |             7.09 |    374        |                3.42 |           6.51 |          7.92  |          4 |              nan |             nan    |
| Library + online update (llm)         |      130   |             8.33 |    398        |                3.38 |           7.76 |          5.35  |        nan |                2 |               4.87 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.67 |                      4.8 |                              5.23 |                 7.22 |
