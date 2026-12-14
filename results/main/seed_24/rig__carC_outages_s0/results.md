# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |     132    |             9.27 |           272 |                5.6  |           7.06 |          0.629 |          0 |              nan |              nan   |
| Library (gwo)                         |     249    |            10.3  |           514 |                5.91 |           6.62 |          2.25  |          4 |              nan |              nan   |
| Library, true condition (gwo)         |     136    |             9.85 |           281 |                5.81 |           7.51 |          2.22  |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |     251    |             9.45 |           517 |                5.91 |           6.58 |          2.85  |          4 |              nan |              nan   |
| Static (bo)                           |     103    |            14.7  |           211 |                4.35 |           5.97 |        377     |          0 |              nan |              nan   |
| Library (bo)                          |     193    |            10.1  |           398 |                4.71 |           6.28 |          1.7   |          4 |              nan |              nan   |
| Library, true condition (bo)          |     130    |             9.88 |           268 |                4.59 |           6.65 |          1.6   |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |     198    |             9.7  |           407 |                4.75 |           6.19 |          5.49  |          4 |              nan |              nan   |
| Library + online update (gwo)         |     249    |            10.5  |           514 |                5.92 |           6.74 |          2.08  |        nan |                1 |               10.4 |
| Library + online update (bo)          |     192    |            10    |           397 |                4.7  |           6.4  |          1.68  |        nan |                1 |               10.5 |
| Raw GPS                               |       7.64 |            14.9  |           nan |                2.67 |           5.23 |        nan     |        nan |              nan |               11   |
| Baseline THETA0                       |     290    |             9.84 |           598 |                5.9  |           9.4  |          3.24  |          0 |              nan |               11.5 |
| Detector R (no tuning)                |     287    |            12.6  |           591 |                6.11 |           9.46 |          2.57  |         25 |              nan |              nan   |
| Static (llm)                          |     152    |            12.6  |           313 |                4.52 |           7.11 |         46.3   |          0 |              nan |              nan   |
| Library (llm)                         |     137    |            10.1  |           283 |                5.21 |           6.34 |          0.56  |          4 |              nan |              nan   |
| Library, true condition (llm)         |     121    |             9.94 |           249 |                5.12 |           6.83 |          0.567 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     135    |             9.52 |           278 |                5.2  |           6.34 |          0.677 |          4 |              nan |              nan   |
| Library + online update (llm)         |     138    |             9.69 |           284 |                5.21 |           6.42 |          0.458 |        nan |                1 |               10.5 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.16 |                     11.5 |                              12.4 |                 7.54 |
