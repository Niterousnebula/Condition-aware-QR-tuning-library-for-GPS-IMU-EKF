# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |        176 |             18   |           362 |                3.96 |           6.74 |          6.72  |          0 |              nan |              nan   |
| Library (gwo)                         |        259 |             12.9 |           534 |                6.37 |          10.7  |          3.91  |          0 |              nan |              nan   |
| Library, true condition (gwo)         |        226 |             14.9 |           466 |                6.35 |          10.3  |          2.4   |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |        263 |             12.9 |           541 |                6.37 |          10    |          3.97  |          0 |              nan |              nan   |
| Static (bo)                           |        123 |             18.9 |           253 |                3.44 |           6.74 |          2.23  |          0 |              nan |              nan   |
| Library (bo)                          |        150 |             19   |           309 |                2.94 |           8.39 |          0.36  |          0 |              nan |              nan   |
| Library, true condition (bo)          |        163 |             17.2 |           336 |                2.93 |           7.29 |          0.253 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |        190 |             19.1 |           391 |                3.09 |           7.25 |          1.61  |          0 |              nan |              nan   |
| Library + online update (gwo)         |        259 |             12.9 |           534 |                6.3  |          10.7  |          3.87  |        nan |                1 |               12.2 |
| Library + online update (bo)          |        150 |             19   |           309 |                2.93 |           8.39 |          0.359 |        nan |                1 |               11.7 |
| Raw GPS                               |        138 |             18.2 |           285 |                2.67 |           6.2  |        nan     |        nan |              nan |               11.6 |
| Baseline THETA0                       |        292 |             16.5 |           602 |                5.73 |           9.96 |          2.47  |          0 |              nan |               13.1 |
| Sage-Husa (adaptive R)                |        238 |             22.7 |           485 |               35.6  |          54.4  |          1.4   |          0 |              nan |              nan   |
| Detector R (no tuning)                |        292 |             16.5 |           602 |                5.73 |           9.96 |          2.47  |          0 |              nan |              nan   |
| Static (llm)                          |        262 |             14.1 |           540 |                6.06 |          10.1  |          1.78  |          0 |              nan |              nan   |
| Library (llm)                         |        295 |             12.1 |           608 |                6.52 |          11.3  |         19.9   |          0 |              nan |              nan   |
| Library, true condition (llm)         |        267 |             17.5 |           550 |                6.56 |          10.7  |         10.8   |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |        294 |             12.1 |           606 |                6.52 |          10.5  |         20.6   |          0 |              nan |              nan   |
| Library + online update (llm)         |        295 |             12.1 |           608 |                6.52 |          11.3  |         19.9   |        nan |                1 |               12.4 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.85 |                     13.1 |                              12.9 |                 7.52 |
