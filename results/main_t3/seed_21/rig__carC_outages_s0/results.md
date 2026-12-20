# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       70.2 |             7.05 |           144 |                6.04 |           7.87 |          0.56  |          0 |              nan |             nan    |
| Library (gwo)                         |      216   |             8.08 |           445 |                5.87 |           6.88 |          1.31  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |      220   |             8.2  |           454 |                5.84 |           7.42 |          1.34  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      216   |             9.54 |           446 |                5.85 |           6.8  |          2.66  |          4 |              nan |             nan    |
| Static (bo)                           |      163   |            11.4  |           335 |                4.06 |           6.28 |         80.6   |          0 |              nan |             nan    |
| Library (bo)                          |      218   |             6.61 |           450 |                6.47 |           8.89 |          0.764 |          4 |              nan |             nan    |
| Library, true condition (bo)          |      179   |             8.85 |           369 |                6.77 |           9.85 |          0.687 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      312   |             8.5  |           644 |                6.63 |           8.87 |          3.53  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      219   |             8.03 |           452 |                5.83 |           6.71 |          1.27  |        nan |                2 |              10.1  |
| Library + online update (bo)          |      213   |             6.1  |           439 |                6.31 |           8.41 |          0.702 |        nan |                2 |              10.2  |
| Raw GPS                               |      138   |            14.5  |           285 |                2.67 |           5.57 |        nan     |        nan |              nan |               9.66 |
| Baseline THETA0                       |      289   |            10.7  |           597 |                5.71 |           9.48 |          3.38  |          0 |              nan |              11.1  |
| Sage-Husa (adaptive R)                |      235   |            18.3  |           478 |               36.7  |          46.7  |          0.967 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      289   |            10.8  |           596 |                5.83 |           8.7  |          2.84  |         27 |              nan |             nan    |
| Static (llm)                          |      265   |             6.32 |           547 |                8.21 |           9.37 |          1.97  |          0 |              nan |             nan    |
| Library (llm)                         |      139   |             7.36 |           287 |                3.25 |           6.13 |          1.33  |          4 |              nan |             nan    |
| Library, true condition (llm)         |      134   |             7.88 |           276 |                3.25 |           6.02 |          1.34  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      254   |            25.4  |           524 |                3.56 |           5.67 |         29.3   |          4 |              nan |             nan    |
| Library + online update (llm)         |      140   |             7.23 |           290 |                3.25 |           5.9  |          1.28  |        nan |                2 |              10.2  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.98 |                     11.1 |                              14.4 |                 7.53 |
