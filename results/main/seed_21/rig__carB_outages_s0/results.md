# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |     166    |             21.3 |         509   |                2.95 |           6.39 |        272     |          0 |              nan |             nan    |
| Library (gwo)                         |      65.6  |             10.3 |         199   |                5.84 |           8.03 |          0.616 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |      86    |             10.5 |         262   |                5.74 |           8.61 |          0.687 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      61.9  |             10.7 |         188   |                5.88 |           8.08 |          0.702 |          4 |              nan |             nan    |
| Static (bo)                           |     168    |             25.6 |         513   |                4.19 |           7.14 |         89.7   |          0 |              nan |             nan    |
| Library (bo)                          |      31.7  |             11.3 |          94.9 |                3.29 |           6.62 |          0.455 |          4 |              nan |             nan    |
| Library, true condition (bo)          |      53.3  |             12   |         162   |                3.33 |           6.73 |          0.568 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      21.8  |             13.8 |          63.1 |                3.3  |           6.45 |          1.16  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      62.7  |             13.3 |         190   |                5.77 |           8.48 |          0.438 |        nan |                2 |               6.51 |
| Library + online update (bo)          |      30.9  |             10.5 |          92.4 |                3.32 |           6.89 |          0.327 |        nan |                2 |               5.67 |
| Raw GPS                               |       8.39 |             19.2 |         nan   |                2.56 |           5.74 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |      61    |             11.3 |         185   |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Detector R (no tuning)                |      63.6  |             15   |         193   |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |      81.6  |             27.7 |         248   |                5.03 |           6.85 |         53.4   |          0 |              nan |             nan    |
| Library (llm)                         |      94.2  |             10.7 |         287   |                6.73 |           9.26 |          0.475 |          4 |              nan |             nan    |
| Library, true condition (llm)         |      93.5  |             11.6 |         285   |                6.69 |           9.91 |          0.423 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      94.7  |             10.8 |         288   |                6.72 |           9.33 |          0.476 |          4 |              nan |             nan    |
| Library + online update (llm)         |      95.2  |             12.6 |         290   |                6.5  |           9.35 |          0.291 |        nan |                2 |               6.58 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.99 |                     6.32 |                              8.04 |                 7.21 |
