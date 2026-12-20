# inavwhu/street00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      11.7  |             14.7 |        41.4   |               1.57  |           1.66 |         24.2   |          0 |              nan |             nan    |
| Library (gwo)                         |       4.33 |             14.6 |         1.34  |               0.887 |           1.89 |         22.1   |          0 |              nan |             nan    |
| Library, true condition (gwo)         |       3.59 |             12.1 |         1.52  |               0.887 |           1.59 |          0.438 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       4.17 |             14.6 |         1.32  |               0.887 |           1.38 |         49.6   |          0 |              nan |             nan    |
| Static (bo)                           |       4.26 |             14.6 |         3.94  |               0.904 |           1.3  |         68.2   |          0 |              nan |             nan    |
| Library (bo)                          |       4.34 |             14.6 |         2.17  |               0.898 |           1.87 |         29.2   |          0 |              nan |             nan    |
| Library, true condition (bo)          |       3.23 |             10.7 |         0.699 |               0.895 |           1.53 |          0.571 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       4.25 |             14.6 |         3.69  |               0.903 |           1.34 |         66.8   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       4.33 |             14.6 |         1.34  |               0.887 |           1.89 |         22.1   |        nan |                1 |               6.11 |
| Library + online update (bo)          |       4.34 |             14.6 |         2.17  |               0.898 |           1.87 |         29.2   |        nan |                1 |               6.11 |
| Raw GPS                               |      12.3  |             14.5 |        44.1   |               0.866 |           1.23 |        nan     |        nan |              nan |               6.16 |
| Baseline THETA0                       |       4.44 |             14.8 |         2.23  |               0.892 |           2.03 |          1.69  |          0 |              nan |               6.1  |
| Sage-Husa (adaptive R)                |      90.6  |             14.7 |        94.2   |             119     |          92.8  |          9.42  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       4.44 |             14.8 |         2.23  |               0.892 |           2.03 |          1.69  |          0 |              nan |             nan    |
| Static (llm)                          |       4.18 |             14.7 |         1.93  |               0.891 |           1.37 |         63     |          0 |              nan |             nan    |
| Library (llm)                         |       4.36 |             14.7 |         2.13  |               0.887 |           1.91 |         42.4   |          0 |              nan |             nan    |
| Library, true condition (llm)         |       3.89 |             13.2 |         2.14  |               0.887 |           1.62 |          0.608 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.2  |             14.7 |         2.22  |               0.887 |           1.4  |         91.5   |          0 |              nan |             nan    |
| Library + online update (llm)         |       4.36 |             14.7 |         2.13  |               0.887 |           1.91 |         42.4   |        nan |                1 |               6.12 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             2.34 |                      6.1 |                              1.76 |                 1.14 |
