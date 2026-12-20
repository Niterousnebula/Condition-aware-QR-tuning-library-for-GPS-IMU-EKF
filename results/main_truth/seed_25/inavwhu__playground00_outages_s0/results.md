# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.7  |             8.67 |      1.56     |             1.48    |           1.62 |         2.13   |          0 |              nan |             nan    |
| Library (gwo)                         |       2.84 |             7.21 |      6.27     |             1.41    |           1.53 |         0.196  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       2.79 |             7.01 |      6.22     |             1.41    |           1.51 |         0.205  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       3.02 |             8.55 |      5.93     |             1.41    |           1.53 |         0.441  |          4 |              nan |             nan    |
| Static (bo)                           |       2.59 |             8.19 |      1.41     |             1.47    |           1.61 |         1.32   |          0 |              nan |             nan    |
| Library (bo)                          |       2.7  |             7.28 |      5.13     |             1.44    |           1.55 |         0.188  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       2.65 |             7.15 |      5.01     |             1.44    |           1.52 |         0.199  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       2.85 |             8.2  |      4.96     |             1.43    |           1.55 |         0.34   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       2.72 |             6.57 |      6.48     |             1.47    |           1.43 |         0.0445 |        nan |                2 |               1.88 |
| Library + online update (bo)          |       2.57 |             6.64 |      5.37     |             1.49    |           1.43 |         0.0393 |        nan |                2 |               1.89 |
| Raw GPS                               |      12.3  |            16.7  |     44.1      |             1.49    |           1.35 |       nan      |        nan |              nan |               4.77 |
| Baseline THETA0                       |       2.47 |             7.17 |      2.76     |             1.45    |           1.61 |        13.3    |          0 |              nan |               2.14 |
| Sage-Husa (adaptive R)                |     952    |           844    |      1.15e+03 |             1.2e+03 |         929    |        26.2    |          0 |              nan |             nan    |
| Detector R (no tuning)                |       3.41 |            12.3  |      1.52     |             1.48    |           1.35 |         0.923  |         56 |              nan |             nan    |
| Static (llm)                          |       2.49 |             7.68 |      1.37     |             1.48    |           1.63 |         3.26   |          0 |              nan |             nan    |
| Library (llm)                         |       2.02 |             5.65 |      1.89     |             1.5     |           1.43 |         0.479  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       2.05 |             5.89 |      1.9      |             1.5     |           1.4  |         0.492  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.99 |            16.8  |      5.82     |             1.5     |           2.26 |       565      |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.8  |             4.52 |      1.92     |             1.5     |           1.38 |         0.325  |        nan |                2 |               1.59 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.01 |                     2.14 |                              1.32 |                0.739 |
