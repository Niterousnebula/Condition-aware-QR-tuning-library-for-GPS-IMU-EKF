# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      62.4  |             7.02 |           128 |                5.95 |           7.34 |          5.48  |          0 |              nan |              nan   |
| Library (gwo)                         |      75.5  |             9.03 |           155 |                4.44 |           6.14 |          0.628 |          4 |              nan |              nan   |
| Library, true condition (gwo)         |      84.4  |             9.7  |           174 |                4.45 |           6.18 |          0.434 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      66.4  |             9.34 |           136 |                4.42 |           6.13 |          0.875 |          6 |              nan |              nan   |
| Static (bo)                           |      75.8  |             6.01 |           156 |                6.19 |           7.68 |          6.22  |          0 |              nan |              nan   |
| Library (bo)                          |      95.3  |             9.57 |           196 |                4.67 |           6.51 |          2.84  |          4 |              nan |              nan   |
| Library, true condition (bo)          |      85.6  |             9.82 |           176 |                4.66 |           6.77 |          2.17  |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      92.5  |             8.47 |           190 |                4.72 |           6.3  |          5.9   |          6 |              nan |              nan   |
| Library + online update (gwo)         |      77.6  |             8.81 |           160 |                4.41 |           5.99 |          0.604 |        nan |                1 |               10.4 |
| Library + online update (bo)          |      95.8  |             9.54 |           197 |                4.66 |           6.38 |          2.82  |        nan |                1 |               10.5 |
| Raw GPS                               |       7.15 |            13.5  |           nan |                2.67 |           5.23 |        nan     |        nan |              nan |               10.5 |
| Baseline THETA0                       |     289    |            11.2  |           595 |                6.17 |           9.37 |          3.19  |          0 |              nan |               11.2 |
| Detector R (no tuning)                |     290    |            10.3  |           597 |                6.1  |           8.53 |          2.84  |         22 |              nan |              nan   |
| Static (llm)                          |     164    |            12.7  |           339 |                3.64 |           6.57 |        121     |          0 |              nan |              nan   |
| Library (llm)                         |     297    |            10.2  |           612 |                6.33 |           7.49 |          9.01  |          4 |              nan |              nan   |
| Library, true condition (llm)         |     247    |            11.9  |           510 |                6.32 |           8.45 |          9.1   |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     302    |             7.77 |           622 |                6.3  |           7.3  |         10.2   |          6 |              nan |              nan   |
| Library + online update (llm)         |     297    |            10.2  |           612 |                6.33 |           7.33 |          8.97  |        nan |                1 |               10.9 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.03 |                     11.2 |                              12.9 |                 7.54 |
