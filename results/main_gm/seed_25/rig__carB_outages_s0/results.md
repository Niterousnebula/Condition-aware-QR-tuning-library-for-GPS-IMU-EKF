# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       38.9 |             13.2 |    116        |                6.63 |           8.67 |         13.1   |          0 |              nan |             nan    |
| Library (gwo)                         |       58.5 |             14.9 |    177        |                3.21 |           7.07 |          0.798 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       55.2 |             14   |    167        |                3.2  |           6.99 |          0.784 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       60.3 |             15   |    183        |                3.2  |           6.49 |          1     |          4 |              nan |             nan    |
| Static (bo)                           |       67.4 |             16   |    205        |                3.11 |           6.29 |         24.9   |          0 |              nan |             nan    |
| Library (bo)                          |       57.9 |             14.9 |    175        |                3.48 |           7.69 |          1.46  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       57.6 |             13.9 |    174        |                3.48 |           7.93 |          1.78  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      226   |             15.1 |    692        |                3.56 |           6.72 |          2.79  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       58.2 |             14.9 |    176        |                3.22 |           6.99 |          0.778 |        nan |                2 |               4.88 |
| Library + online update (bo)          |       57.9 |             14.9 |    175        |                3.48 |           7.66 |          1.46  |        nan |                2 |               5.59 |
| Raw GPS                               |       93.9 |             15.8 |    287        |                2.56 |           5.91 |        nan     |        nan |              nan |               3.5  |
| Baseline THETA0                       |       60.2 |             15.3 |    182        |                4    |           7.12 |          0.73  |          0 |              nan |               5.84 |
| Sage-Husa (adaptive R)                |      511   |             22.9 |      1.51e+03 |              359    |          80.9  |          1.39  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       60.2 |             15.3 |    182        |                4    |           7.12 |          0.73  |          0 |              nan |             nan    |
| Static (llm)                          |      104   |             11.9 |    316        |                8.25 |          10    |          5.6   |          0 |              nan |             nan    |
| Library (llm)                         |      114   |             14.6 |    347        |                6.65 |           8.15 |          4.9   |          3 |              nan |             nan    |
| Library, true condition (llm)         |      117   |             13.5 |    357        |                6.62 |           8.8  |          5.32  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      101   |             16   |    309        |                6.71 |           8.39 |          5.01  |          4 |              nan |             nan    |
| Library + online update (llm)         |      113   |             14.6 |    345        |                6.66 |           8.14 |          4.81  |        nan |                2 |               6.88 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.85 |                     5.84 |                              8.12 |                 7.18 |
