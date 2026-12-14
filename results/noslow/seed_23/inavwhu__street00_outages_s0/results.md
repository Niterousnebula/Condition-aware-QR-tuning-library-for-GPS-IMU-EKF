# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.33 |            15    |        nan    |               0.866 |           1.2  |        nan     |        nan |              nan |               5.55 |
| Baseline THETA0                       |       2.39 |             7.31 |          2.27 |               0.891 |           1.31 |          7.78  |          0 |              nan |               3.27 |
| Detector R (no tuning)                |       2.02 |             5.76 |          2.25 |               0.891 |           1.26 |          0.666 |         67 |              nan |             nan    |
| Static (llm)                          |       2.36 |             7.3  |          1.79 |               0.96  |           1.32 |          4.75  |          0 |              nan |             nan    |
| Library (llm)                         |       1.85 |             5.26 |          1.49 |               0.885 |           1.23 |          0.36  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.8  |             5.06 |          1.49 |               0.885 |           1.21 |          0.368 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      10.8  |            38.4  |          2.1  |               0.885 |           3.23 |        199     |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.62 |             4.16 |          1.49 |               0.885 |           1.2  |          0.271 |        nan |                2 |               3.18 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.37 |                     3.27 |                              1.69 |                0.845 |
