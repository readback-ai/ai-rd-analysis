# GENERATED quarterly report — scripts/report.py

> Q1-2024 columns are a detector-validity check and review-practice baseline,
> NOT an AI-usage estimate: the detectable channels (trailers, agent accounts,
> branch conventions) did not exist yet, while autocomplete-era assistance was
> already widespread and is invisible to every layer. All rates are floors
> (one quantified exception: the two-sided bound section).

## Contributor-weighted metrics
```
period   weighting        repos           ai_code       ai_involved            merged       rejected_w8          limbo_w8      human_review         ai_review  other_bot_review         no_review           insider       self_merged         m_hum_rev          m_ai_rev          m_no_rev
Q1-2024  equal-weight       464    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]   77.3 [75.2,79.1]   14.4 [13.1,15.9]    8.3 [ 7.1, 9.7]   52.1 [49.0,55.2]    0.4 [ 0.1, 0.9]    0.7 [ 0.4, 1.1]   47.2 [44.2,50.1]   34.1 [31.1,36.9]   55.6 [52.9,58.5]   61.9 [58.5,65.2]    0.5 [ 0.1, 1.2]   37.4 [34.1,40.8]
Q1-2024  contrib-weight     464    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]   75.6 [69.4,81.2]   16.2 [12.5,21.0]    8.2 [ 5.8,11.3]   57.7 [50.7,63.9]    0.8 [ 0.0, 2.4]    0.8 [ 0.4, 1.4]   41.3 [35.3,48.2]   30.5 [26.3,35.1]   53.8 [48.7,59.3]   68.5 [60.0,75.9]    0.8 [ 0.0, 2.4]   30.6 [23.3,38.6]
Q4-2025  equal-weight       823    3.3 [ 2.6, 4.1]    4.6 [ 3.7, 5.4]   71.5 [69.8,73.2]   16.3 [15.2,17.4]   12.2 [11.1,13.3]   50.3 [48.1,52.5]   14.3 [12.6,16.1]    3.7 [ 2.6, 4.9]   42.4 [40.1,44.8]   35.9 [33.7,38.2]   54.9 [52.7,57.0]   63.9 [61.4,66.5]   15.4 [13.5,17.3]   30.2 [27.9,32.8]
Q4-2025  contrib-weight     823    2.0 [ 1.6, 2.6]    3.0 [ 2.4, 3.7]   72.0 [68.4,74.8]   17.7 [15.5,20.6]   10.3 [ 8.9,11.9]   60.2 [55.6,64.0]   24.2 [18.0,30.9]    3.2 [ 2.1, 4.4]   31.5 [27.2,36.6]   34.7 [30.6,39.1]   51.9 [46.6,57.0]   73.5 [67.9,78.4]   25.8 [19.3,32.6]   21.1 [16.4,26.7]
Q1-2026  equal-weight      1008   12.0 [10.9,13.1]   13.6 [12.5,14.8]   68.2 [66.7,69.8]   18.1 [17.0,19.1]   13.8 [12.6,15.0]   43.2 [41.3,45.3]   15.9 [14.3,17.6]    3.7 [ 2.8, 4.6]   48.4 [46.3,50.5]   34.7 [32.8,36.8]   53.1 [51.1,55.1]   57.7 [55.3,60.0]   17.5 [15.8,19.3]   35.5 [33.1,38.0]
Q1-2026  contrib-weight    1008    8.7 [ 7.6, 9.9]   10.3 [ 9.1,11.7]   66.8 [63.2,70.1]   21.5 [18.9,24.6]   11.7 [10.3,13.1]   55.0 [51.0,58.5]   27.9 [22.6,33.8]    4.0 [ 2.7, 5.5]   33.3 [29.5,37.8]   33.0 [29.3,36.7]   52.5 [48.2,57.1]   70.6 [65.7,75.3]   29.4 [23.2,36.0]   22.1 [17.8,26.8]
WARN Q2-2026: 1 qualifying repos lack contributor weights (default 1.0) — e.g. ['sgl-project/ci-data']
Q2-2026  equal-weight      1152   15.8 [14.6,17.0]   18.7 [17.5,20.0]   66.0 [64.5,67.6]   17.7 [16.8,18.6]   16.3 [15.0,17.6]   39.9 [37.9,41.8]   16.2 [14.7,17.8]    5.0 [ 3.9, 6.0]   50.0 [48.0,51.9]   33.4 [31.5,35.3]   54.3 [52.4,56.2]   55.8 [53.5,58.1]   17.9 [16.1,19.6]   36.0 [33.7,38.2]
Q2-2026  contrib-weight    1152   13.8 [12.2,15.3]   17.0 [15.2,18.7]   63.3 [59.9,66.5]   22.0 [20.0,24.5]   14.7 [12.8,16.6]   53.3 [50.0,56.5]   26.2 [21.6,30.8]    6.3 [ 4.7, 8.2]   34.1 [31.2,37.3]   31.1 [27.3,35.1]   53.0 [48.6,57.4]   71.4 [67.0,75.0]   28.7 [23.6,33.6]   20.4 [17.0,24.6]
Q3-2026  equal-weight      1018   15.5 [14.2,16.8]   19.6 [18.4,21.0]   62.7 [60.9,64.4]   17.5 [16.6,18.5]   19.8 [18.4,21.3]   40.9 [38.9,42.9]   16.7 [15.0,18.4]    5.5 [ 4.5, 6.5]   48.6 [46.6,50.6]   29.7 [27.8,31.7]   49.8 [47.7,51.8]   60.0 [57.6,62.4]   17.9 [16.1,19.7]   32.1 [29.9,34.4]
Q3-2026  contrib-weight    1018   15.1 [13.3,17.0]   20.2 [18.3,22.1]   61.4 [57.7,64.7]   21.5 [19.3,24.0]   17.1 [15.3,19.0]   51.8 [48.6,54.9]   26.0 [21.1,31.4]    7.8 [ 5.8,10.1]   35.4 [31.9,39.3]   29.4 [26.3,32.7]   49.6 [45.6,53.7]   71.3 [66.8,75.4]   28.6 [22.4,34.6]   20.6 [16.6,25.5]

```

## Figure 2: Traceable AI usage over time (CW, 95% CI)
```
Figure 2: Traceable AI usage over time
contributor-weighted repo means, bootstrap 95% CI; merged = w8 rule; LOC capped 20k/PR; all values are floors
period    repos  AI% of submitted PRs    AI% of merged PRs   AI-PR% of subm LOC  AI-PR% of merged LOC
Q1-2024     464      0.0% [ 0.0, 0.0]     0.0% [ 0.0, 0.0]     0.0% [ 0.0, 0.0]      0.0% [ 0.0, 0.0]
Q4-2025     823      3.0% [ 2.4, 3.7]     2.2% [ 1.6, 2.9]     4.4% [ 3.5, 5.5]      2.6% [ 1.9, 3.5]
Q1-2026    1008     10.3% [ 9.0,11.6]     8.7% [ 7.5,10.1]    13.6% [12.0,15.4]     10.9% [ 9.4,12.7]
Q2-2026    1152     17.0% [15.3,18.7]    16.4% [14.4,18.5]    22.8% [20.5,25.1]     20.6% [17.9,23.1]
Q3-2026    1018     20.2% [18.4,22.2]    20.5% [18.4,22.7]    26.1% [23.8,28.5]     25.1% [22.4,28.0]

```

## Figure 3: Merged LOC per core contributor over time (CW, 95% CI)
```
Figure 3: Submitted and merged LOC per core contributor over time
contributor-weighted repo means, bootstrap 95% CI; merged = w8 rule; core = insider PR authors; repos with >=2 insider authors
period    repos    CW submitted kLOC/author  x base     CW merged kLOC/author  x base
Q1-2024     251         10.08 [ 6.99,13.46]   1.00x        7.06 [ 4.94, 9.88]   1.00x
Q4-2025     469         14.63 [ 9.86,22.51]   1.45x       10.62 [ 6.90,16.86]   1.50x
Q1-2026     531         16.85 [13.33,21.46]   1.67x       11.13 [ 8.89,14.05]   1.58x
Q2-2026     583         27.87 [20.00,38.92]   2.77x       19.85 [13.64,28.04]   2.81x
Q3-2026     513         42.14 [26.53,64.81]   4.18x       31.74 [18.60,52.61]   4.50x

```

## Layered decomposition (pooled)
```
period        PRs A marker% B agent% C branch%  union%
Q1-2024     72272     0.00%    0.00%     0.00%   0.00%
Q4-2025    134065     2.62%    0.97%     0.26%   3.85%
Q1-2026    197854     9.65%    1.21%     0.99%  11.84%
Q2-2026    284626    13.35%    0.44%     3.48%  17.27%
Q3-2026    352095    13.44%    1.11%     5.01%  19.56%

```

## Slices: involvement
```

=== repo-scoped ===
period    repos           ai_involved               hum_rev                ai_rev                merged
Q1-2024     146    0.0 [ 0.0, 0.0]   61.5 [45.4,74.6]    0.4 [ 0.0, 1.7]   81.2 [77.0,84.2]
Q4-2025     176    3.9 [ 2.3, 5.8]   59.6 [51.6,67.6]   23.0 [13.7,35.5]   72.5 [67.5,75.9]
Q1-2026     195   11.0 [ 7.5,15.0]   54.4 [44.0,61.8]   29.9 [20.4,39.5]   66.2 [61.8,70.1]
Q2-2026     210   13.9 [ 9.9,17.9]   53.5 [46.7,58.9]   25.9 [17.5,35.0]   63.8 [58.9,67.8]
Q3-2026     212   15.0 [10.6,19.0]   56.6 [50.9,61.5]   25.0 [14.4,34.8]   62.5 [58.3,66.4]

=== AI-heavy ===
period    repos           ai_involved               hum_rev                ai_rev                merged
Q1-2024      77    0.0 [ 0.0, 0.0]   48.6 [34.7,63.3]    0.0 [ 0.0, 0.0]   86.0 [82.5,89.2]
Q4-2025     119    5.5 [ 2.6,10.6]   49.6 [41.4,57.1]   11.8 [ 5.6,22.2]   80.5 [75.3,83.2]
Q1-2026     144   11.0 [ 6.3,17.8]   47.0 [36.4,54.1]   12.2 [ 6.5,21.0]   78.3 [71.0,83.1]
Q2-2026     162   13.4 [ 8.1,20.7]   52.1 [35.7,65.2]   21.0 [10.6,35.3]   72.6 [67.1,76.2]
Q3-2026     134   19.3 [15.0,24.2]   42.5 [36.1,49.0]   32.5 [21.9,42.1]   69.8 [64.7,74.1]

=== AI-majority ===
period    repos           ai_involved               hum_rev                ai_rev                merged
Q1-2024     241    0.0 [ 0.0, 0.0]   58.2 [48.1,65.5]    1.0 [ 0.0, 3.5]   71.9 [62.8,79.3]
Q4-2025     528    2.3 [ 1.9, 2.8]   62.4 [56.5,66.9]   26.9 [18.7,34.8]   70.2 [65.4,74.0]
Q1-2026     669   10.0 [ 8.9,11.2]   56.6 [52.1,60.6]   30.4 [23.2,38.0]   64.8 [60.6,69.0]
Q2-2026     780   18.3 [16.6,19.9]   53.5 [49.7,57.2]   27.2 [22.0,32.4]   61.5 [57.5,65.8]
Q3-2026     672   21.5 [19.1,23.9]   51.9 [48.2,55.5]   25.4 [19.1,31.9]   60.0 [55.3,64.2]

=== private ===
period    repos           ai_involved               hum_rev                ai_rev                merged
Q1-2024     223    0.0 [ 0.0, 0.0]   54.7 [44.8,62.7]    1.7 [ 0.0, 5.0]   83.4 [81.5,85.3]
Q4-2025     444    4.4 [ 3.4, 5.6]   55.6 [47.5,62.8]   22.4 [15.1,30.4]   73.8 [69.5,77.4]
Q1-2026     566   14.5 [12.7,16.6]   48.0 [41.4,53.6]   25.9 [18.9,32.8]   66.4 [61.9,70.8]
Q2-2026     663   21.0 [19.3,23.0]   46.9 [42.6,51.3]   25.5 [19.5,32.1]   63.2 [57.7,68.1]
Q3-2026     566   24.3 [21.7,26.9]   45.3 [40.8,50.1]   24.6 [18.6,31.2]   61.9 [56.3,66.5]

=== community ===
period    repos           ai_involved               hum_rev                ai_rev                merged
Q1-2024      68    0.0 [ 0.0, 0.0]   62.9 [47.6,75.4]    0.1 [ 0.0, 0.4]   69.1 [51.6,82.5]
Q4-2025     110    2.2 [ 1.2, 3.8]   66.6 [60.3,72.6]   28.2 [12.1,46.4]   70.2 [61.4,77.3]
Q1-2026     138    6.6 [ 4.4, 9.2]   62.1 [57.7,67.0]   31.2 [16.2,47.2]   66.3 [56.3,75.7]
Q2-2026     146   12.9 [ 8.7,17.3]   61.9 [54.6,69.8]   27.9 [16.5,40.1]   61.9 [53.1,70.0]
Q3-2026     119   18.6 [13.9,23.4]   56.4 [50.3,63.0]   27.0 [13.8,43.6]   56.4 [49.2,66.0]

=== public ===
period    repos           ai_involved               hum_rev                ai_rev                merged
Q1-2024     173    0.0 [ 0.0, 0.0]   56.7 [45.5,68.4]    0.0 [ 0.0, 0.0]   68.8 [56.7,80.2]
Q4-2025     269    1.3 [ 0.9, 1.8]   61.6 [56.0,66.6]   22.9 [16.0,30.1]   70.8 [67.5,73.5]
Q1-2026     304    6.3 [ 5.2, 7.4]   60.5 [55.5,64.6]   28.3 [21.9,34.3]   67.9 [64.4,70.8]
Q2-2026     343   13.6 [11.3,15.7]   56.7 [52.5,60.3]   25.8 [20.3,31.3]   64.9 [62.0,67.7]
Q3-2026     333   14.1 [11.8,17.1]   59.9 [54.9,63.8]   27.7 [21.2,34.3]   64.6 [60.8,68.0]

```

## Slices: self-merge
```

=== repo-scoped ===
period    repos           self_merged           ai_of_selfm          ai_of_otherm       humrev_selfm_ai      humrev_selfm_non
Q1-2024     146   52.9 [43.1,61.6]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]                   n/a   67.0 [47.9,84.1]
Q4-2025     176   49.0 [42.6,56.4]    2.1 [ 0.7, 4.0]    5.0 [ 2.4, 8.9]   49.8 [24.9,92.7]   65.4 [50.4,78.4]
Q1-2026     195   47.0 [40.7,54.0]    8.4 [ 4.9,12.2]   11.9 [ 7.5,16.7]   74.6 [47.5,92.9]   65.5 [51.3,77.8]
Q2-2026     210   46.3 [41.4,51.6]   14.6 [ 8.7,20.5]   14.4 [10.1,19.5]   73.3 [57.3,83.7]   67.9 [57.0,75.9]
Q3-2026     212   44.4 [39.4,49.6]   13.6 [ 8.0,19.2]   17.3 [ 9.8,26.9]   76.7 [64.0,84.8]   71.3 [59.5,78.9]

=== AI-heavy ===
period    repos           self_merged           ai_of_selfm          ai_of_otherm       humrev_selfm_ai      humrev_selfm_non
Q1-2024      77   51.9 [43.9,58.7]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]                   n/a   49.6 [33.8,69.4]
Q4-2025     119   65.0 [47.8,77.2]    5.3 [ 2.3,10.0]    4.2 [ 1.7, 8.7]   43.4 [21.2,65.8]   50.2 [39.1,60.7]
Q1-2026     144   61.6 [46.4,73.8]   12.3 [ 6.8,22.2]    7.0 [ 3.7,12.2]   43.6 [25.2,65.5]   49.3 [35.8,58.1]
Q2-2026     162   63.1 [48.4,73.4]   13.5 [ 7.7,22.8]    8.6 [ 4.7,14.0]   33.0 [20.0,49.3]   57.8 [35.4,72.7]
Q3-2026     134   51.2 [41.9,60.0]   22.2 [15.9,30.8]   15.7 [12.3,19.7]   43.0 [31.8,55.8]   41.4 [31.2,52.7]

=== AI-majority ===
period    repos           self_merged           ai_of_selfm          ai_of_otherm       humrev_selfm_ai      humrev_selfm_non
Q1-2024     241   54.6 [47.9,61.4]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]                   n/a   63.2 [50.4,74.5]
Q4-2025     528   50.8 [45.7,56.8]    1.0 [ 0.6, 1.4]    1.8 [ 1.0, 2.9]   65.8 [46.4,79.4]   71.7 [65.3,77.7]
Q1-2026     669   52.3 [47.0,58.3]    7.8 [ 6.4, 9.2]    8.4 [ 6.7,10.4]   67.8 [54.6,79.1]   67.1 [58.9,73.9]
Q2-2026     780   52.0 [47.1,57.1]   19.5 [17.0,22.3]   15.1 [13.5,16.7]   69.4 [60.5,78.7]   66.1 [59.1,72.9]
Q3-2026     672   50.8 [45.8,56.3]   25.3 [21.4,28.6]   18.5 [16.2,20.6]   66.4 [57.1,75.7]   65.3 [57.2,72.9]

=== private ===
period    repos           self_merged           ai_of_selfm          ai_of_otherm       humrev_selfm_ai      humrev_selfm_non
Q1-2024     223   60.5 [54.0,67.7]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]                   n/a   54.8 [43.4,64.8]
Q4-2025     444   56.8 [50.3,62.7]    3.3 [ 2.1, 4.6]    4.1 [ 2.6, 5.6]   53.6 [31.8,70.9]   64.2 [56.3,71.0]
Q1-2026     566   57.9 [52.1,62.8]   13.0 [10.7,15.6]   12.5 [10.0,15.2]   59.4 [44.9,72.5]   57.9 [47.9,67.1]
Q2-2026     663   57.2 [51.8,62.4]   23.1 [19.6,26.1]   17.8 [15.6,20.1]   61.4 [48.8,71.7]   58.7 [48.6,66.3]
Q3-2026     566   56.5 [51.0,62.3]   28.9 [24.9,33.0]   22.1 [18.7,25.9]   62.6 [52.5,71.9]   56.7 [47.7,64.7]

=== community ===
period    repos           self_merged           ai_of_selfm          ai_of_otherm       humrev_selfm_ai      humrev_selfm_non
Q1-2024      68   44.1 [37.2,52.9]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]                   n/a   66.0 [40.3,86.4]
Q4-2025     110   44.1 [31.7,59.1]    0.8 [ 0.2, 1.8]    1.6 [ 0.4, 4.0]   83.2 [37.0,94.9]   69.1 [56.7,80.5]
Q1-2026     138   43.6 [32.6,55.8]    5.1 [ 3.1, 7.1]    4.5 [ 2.7, 8.0]   69.1 [49.2,89.4]   66.0 [53.3,77.6]
Q2-2026     146   43.6 [31.8,58.4]   13.7 [ 8.0,20.6]   10.3 [ 6.8,14.6]   64.1 [45.6,79.5]   71.5 [56.2,82.6]
Q3-2026     119   36.0 [29.7,43.7]   21.1 [13.1,28.4]   16.1 [11.1,21.2]   59.7 [38.1,77.0]   69.0 [54.8,82.2]

=== public ===
period    repos           self_merged           ai_of_selfm          ai_of_otherm       humrev_selfm_ai      humrev_selfm_non
Q1-2024     173   54.2 [47.5,61.9]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]                   n/a   74.5 [62.3,83.3]
Q4-2025     269   53.8 [49.1,58.7]    0.3 [ 0.1, 0.5]    1.6 [ 0.8, 2.7]   37.5 [ 0.0,100.0]   71.7 [63.8,78.7]
Q1-2026     304   52.4 [47.6,57.1]    4.0 [ 2.9, 5.3]    6.6 [ 4.8, 8.5]   87.2 [75.7,94.2]   74.6 [67.2,80.8]
Q2-2026     343   52.9 [48.9,56.6]   12.9 [ 9.9,16.2]   12.0 [10.1,14.4]   80.0 [71.5,86.9]   70.7 [63.6,76.9]
Q3-2026     333   49.5 [44.9,54.1]   13.9 [10.8,17.7]   12.5 [10.0,15.2]   80.3 [73.1,86.4]   72.8 [65.9,79.4]

```

## Balanced-panel sensitivity
```
balanced panel: 313 repos qualify in all 5 quarters
period        panel ai_involved         cross-section
Q1-2024      0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]
Q4-2025      3.0 [ 2.2, 4.0]    3.0 [ 2.4, 3.6]
Q1-2026      9.9 [ 8.3,11.7]   10.3 [ 9.1,11.7]
Q2-2026     15.7 [13.3,18.1]   17.0 [15.1,18.7]
Q3-2026     19.3 [15.9,22.5]   20.2 [18.3,22.0]

```

## Reviewer profile of merged PRs (unmerged = implicitly rejected)
```

=== repo-scoped ===
period    repos            m_hum_only             m_ai_only                m_both             m_neither
Q1-2024     146   69.7 [52.8,84.9]    0.3 [ 0.0, 1.0]    0.1 [ 0.0, 0.2]   29.9 [17.0,46.9]
Q4-2025     176   54.7 [43.1,67.5]    3.4 [ 2.0, 5.6]   19.0 [ 9.9,30.0]   22.9 [13.5,35.9]
Q1-2026     195   49.0 [38.1,59.7]    7.1 [ 2.2,13.4]   23.5 [14.8,32.9]   20.4 [13.9,28.7]
Q2-2026     210   51.7 [43.1,60.4]    4.6 [ 2.4, 7.2]   23.4 [14.2,31.4]   20.3 [14.7,27.3]
Q3-2026     212   56.1 [44.4,66.7]    3.7 [ 2.1, 5.8]   22.6 [11.4,34.6]   17.5 [12.4,23.9]

=== AI-heavy ===
period    repos            m_hum_only             m_ai_only                m_both             m_neither
Q1-2024      77   54.5 [38.5,70.7]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]   45.5 [28.7,62.2]
Q4-2025     119   49.7 [41.5,58.4]    5.3 [ 2.1,10.7]    6.9 [ 2.9,13.6]   38.1 [26.4,46.4]
Q1-2026     144   49.3 [36.6,57.9]    5.8 [ 2.8,10.8]    6.3 [ 3.2,11.3]   38.6 [31.2,47.3]
Q2-2026     162   52.7 [31.4,69.9]   12.9 [ 6.9,24.0]    9.2 [ 4.4,15.6]   25.3 [17.7,37.4]
Q3-2026     134   38.5 [29.4,49.6]   18.9 [11.4,25.5]   15.3 [ 9.4,20.6]   27.3 [19.8,34.0]

=== AI-majority ===
period    repos            m_hum_only             m_ai_only                m_both             m_neither
Q1-2024     241   70.7 [59.4,79.8]    0.8 [ 0.0, 2.6]    0.3 [ 0.0, 0.8]   28.2 [19.7,37.8]
Q4-2025     528   52.7 [45.6,60.4]    4.8 [ 3.1, 7.2]   24.4 [17.0,33.1]   18.1 [12.9,26.1]
Q1-2026     669   46.5 [40.5,52.8]    5.9 [ 3.9, 8.5]   26.8 [19.5,35.4]   20.7 [15.9,26.9]
Q2-2026     780   48.9 [43.5,54.1]    4.9 [ 3.5, 6.6]   24.4 [18.8,29.6]   21.8 [17.5,27.4]
Q3-2026     672   49.1 [43.3,55.3]    4.0 [ 3.1, 5.2]   23.8 [16.5,31.4]   23.1 [17.9,29.2]

=== private ===
period    repos            m_hum_only             m_ai_only                m_both             m_neither
Q1-2024     223   60.5 [50.4,69.4]    1.2 [ 0.0, 3.9]    0.5 [ 0.0, 1.2]   37.8 [28.4,48.8]
Q4-2025     444   47.6 [39.0,56.1]    5.2 [ 3.3, 7.3]   19.7 [11.8,28.3]   27.5 [19.8,37.2]
Q1-2026     566   41.3 [34.1,48.3]    8.1 [ 4.8,11.8]   20.4 [12.9,28.9]   30.2 [23.2,38.8]
Q2-2026     663   43.6 [37.8,49.7]    7.5 [ 5.4,10.2]   20.1 [14.1,26.2]   28.8 [22.9,36.5]
Q3-2026     566   43.6 [37.1,50.6]    6.9 [ 4.9, 9.1]   19.6 [12.6,27.6]   29.9 [22.8,37.6]

=== community ===
period    repos            m_hum_only             m_ai_only                m_both             m_neither
Q1-2024      68   74.6 [57.4,90.2]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.1]   25.4 [10.2,46.9]
Q4-2025     110   55.5 [42.9,70.5]    4.5 [ 1.2, 9.2]   24.3 [10.5,42.3]   15.6 [ 8.1,24.2]
Q1-2026     138   52.1 [39.3,65.9]    4.9 [ 2.0, 9.4]   26.0 [12.9,40.8]   16.9 [11.1,23.5]
Q2-2026     146   58.9 [45.2,71.8]    5.3 [ 2.3, 8.9]   22.6 [13.6,34.4]   13.2 [ 9.3,18.3]
Q3-2026     119   56.5 [40.4,70.3]    4.2 [ 2.4, 6.3]   24.1 [10.3,41.0]   15.2 [ 8.7,23.0]

=== public ===
period    repos            m_hum_only             m_ai_only                m_both             m_neither
Q1-2024     173   76.6 [65.5,84.4]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]   23.4 [14.9,35.8]
Q4-2025     269   58.6 [51.7,65.5]    3.7 [ 2.5, 5.5]   20.1 [13.5,27.1]   17.6 [12.9,22.9]
Q1-2026     304   53.4 [47.5,59.4]    3.5 [ 2.3, 4.9]   27.1 [21.0,33.3]   16.0 [12.0,20.6]
Q2-2026     343   52.0 [46.3,56.8]    3.7 [ 2.6, 5.1]   25.8 [20.4,30.7]   18.5 [14.6,22.8]
Q3-2026     333   53.2 [47.2,59.7]    3.6 [ 2.5, 5.0]   27.4 [20.2,33.6]   15.8 [12.1,20.0]

```

## Two-sided bound (weak-prefix indeterminates)
```
headline ai_involved: two-sided bound (CW)
period       upper (reported)    lower (strict C)  delta pp
Q1-2024                 0.00%               0.00%     0.00
Q4-2025                 2.99%               2.98%     0.01
Q1-2026                10.31%              10.29%     0.01
Q2-2026                16.96%              16.85%     0.10
Q3-2026                20.20%              20.11%     0.09

```

## Involvement sensitivity to bot-authored PRs in the denominator
```
involvement sensitivity to BOT-AUTHORED PRs in the denominator
published   = profile 'all', as reported (every bot PR in the denominator)
no-dilution = non-AI bot PRs dropped, layer-B coding agents KEPT — the clean counterfactual for denominator dilution
no-bots     = profile 'pr' (ALL bot authors dropped, INCLUDING agents): removes AI signal too, so it can move the OTHER way
the three columns share ONE repo set (all three defined) so the deltas are within-repo; pub(all) is the published column over every qualifying repo, for comparison
shares are contributor-weighted like the rates, not raw PR counts: dilbot% = non-AI bot authors (what no-dilution drops), bot% = all bot authors (what no-bots drops)
period    repos pub(all)           published         no-dilution             no-bots  dilbot%   bot%
Q1-2024     439     0.0%    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]    0.0 [ 0.0, 0.0]     4.0%   4.0%
Q4-2025     762     3.0%    2.9 [ 2.3, 3.6]    3.2 [ 2.5, 4.0]    2.5 [ 2.0, 3.1]     5.3%   6.0%
Q1-2026     924    10.3%   10.3 [ 9.1,11.6]   11.3 [ 9.9,12.8]   10.4 [ 9.0,12.0]     6.4%   7.4%
Q2-2026    1037    17.0%   17.1 [15.3,18.8]   18.5 [16.6,20.5]   17.9 [16.1,19.8]     7.5%   8.1%
Q3-2026     921    20.2%   20.4 [18.5,22.3]   22.3 [20.3,24.3]   21.5 [19.5,23.3]     8.2%   9.2%

```

## Productivity decomposition (authors vs output/author)
```
balanced repo panel: 375 repos (pooled)
period        PRs  authors PRs/auth merged/auth klines/auth
Q1-2024     62648    10779     5.81        4.41        1.62
Q4-2025     80728    13711     5.89        4.19        2.03
Q1-2026    101031    18649     5.42        3.43        1.91
Q2-2026    117433    22873     5.13        3.01        1.87
Q3-2026    153244    29429     5.21        2.97        2.18

```

## Persistent-author productivity (same person, same repo)
```
persistent same-repo authors (active Q1-2024 AND Q3-2026): 1263
  PRs/quarter            2024 mean  19.06 median  7.0 | 2026 mean  27.79 median  7.0
  merged/quarter         2024 mean  15.25 median  5.0 | 2026 mean  21.33 median  4.0
  AI-using in 2026       n=  493  merged/q 20.60->34.95 (1.70x)  klines/q 9.08->31.16 (3.43x)
  non-AI in 2026         n=  770  merged/q 11.82->12.61 (1.07x)  klines/q 4.30->9.59 (2.23x)
  (adopter selection caveat: AI-users were already ~2x heavier contributors in 2024; descriptive, not causal)

```

## Core-contributor merged LOC (CW)
```
period    repos  CW merged kLOC / core author
Q1-2024     251                          7.06
Q4-2025     469                         10.62
Q1-2026     531                         11.13
Q2-2026     583                         19.85
Q3-2026     513                         31.74

```

## Core-contributor merged LOC split by AI involvement (CW, 95% CI)
```
core-contributor merged (w8) kLOC split by AI involvement (CW, bootstrap 95% CI; floors: undetected AI counts as nonAI)
AI-user columns are per AI-USING core author and sum to their total; noAI-author LOC never enters them
period    repos AI-user repos      noAI-author kLOC    AI-user AI-PR kLOC  AI-user nonAI-PR kLOC
Q1-2024     251             0    7.06 [ 4.85, 9.91]         (no AI users)          (no AI users)
Q4-2025     463            83    7.06 [ 5.72, 8.51]    4.30 [ 1.45, 9.00]    36.08 [10.06,84.36]
Q1-2026     511           318    6.59 [ 5.04, 8.78]    4.20 [ 2.96, 5.76]    17.97 [12.70,23.88]
Q2-2026     517           440    6.19 [ 5.07, 7.48]    8.93 [ 5.46,14.01]    22.18 [15.77,29.36]
Q3-2026     445           392   12.05 [ 8.15,17.07]   15.33 [10.05,21.47]   54.90 [15.45,130.45]

```

## Figure A1: Merged LOC per core author by adoption cohort (pooled, 95% CI on total)
```
merged (w8) kLOC per CORE author by fixed adoption cohort (pooled author-level means over quarter-active members; bootstrap 95% CI on total)
  fleet: fleet operators: >=300 merged PRs in some quarter (assigned before the AI-timing cohorts)
  early: early adopters: first PR with AI evidence by end of 2026-02
  medium: middle adopters: first AI evidence 2026-03..2026-04
  late: late adopters: first AI evidence 2026-05 or later
  never: non-adopters: no PR with AI evidence in the study period
undetected AI counts as nonAI (floors)

period   cohort   authors  AI kLOC nonAI kLOC total kLOC          95% CI  median
Q1-2024  fleet         18     0.00      47.04      47.04   [25.25, 71.44]   24.40
Q1-2024  early        191     0.00      11.19      11.19   [ 7.97, 15.00]    2.11
Q1-2024  medium       137     0.00       8.53       8.53   [ 5.33, 12.31]    2.42
Q1-2024  late         202     0.00       5.46       5.46   [ 3.55,  7.98]    0.87
Q1-2024  never        923     0.00       3.71       3.71   [ 3.16,  4.32]    0.43
Q4-2025  fleet         32     7.07      84.48      91.55   [58.15,131.78]   47.41
Q4-2025  early        511     1.28      14.93      16.21   [13.63, 18.90]    4.64
Q4-2025  medium       412     0.00       9.35       9.35   [ 7.48, 11.38]    2.39
Q4-2025  late         571     0.00       6.31       6.31   [ 5.24,  7.47]    1.48
Q4-2025  never       1623     0.00       5.43       5.43   [ 4.41,  6.94]    0.60
Q1-2026  fleet         47    25.47      99.95     125.43   [85.04,172.25]   72.54
Q1-2026  early        585     6.12      15.95      22.08   [19.12, 25.38]    7.78
Q1-2026  medium       585     0.98      10.52      11.50   [ 9.49, 13.73]    2.99
Q1-2026  late         660     0.00       9.68       9.68   [ 8.25, 11.23]    2.13
Q1-2026  never       1631     0.00       5.34       5.34   [ 4.52,  6.35]    0.71
Q2-2026  fleet         54   150.44     223.08     373.52   [175.96,669.53]  135.28
Q2-2026  early        506     9.44      15.45      24.89   [20.87, 29.20]    7.79
Q2-2026  medium       625     5.66      14.09      19.74   [17.04, 22.74]    6.64
Q2-2026  late         964     2.16      10.07      12.23   [10.58, 13.90]    2.88
Q2-2026  never       1618     0.00       5.14       5.14   [ 4.52,  5.81]    0.73
Q3-2026  fleet         52   123.54     418.13     541.67   [371.90,737.77]  356.84
Q3-2026  early        465    12.72      18.59      31.31   [26.16, 36.64]    7.37
Q3-2026  medium       515    12.21      17.45      29.66   [21.61, 41.29]    5.28
Q3-2026  late        1093     5.88      12.80      18.67   [16.26, 21.47]    5.36
Q3-2026  never       1427     0.00       7.80       7.80   [ 6.87,  8.84]    1.01

```

## Merged LOC by approval channel
```
period    merged MLOC humanRev% botOnly% selfUnrev% otherUnrev%
Q1-2024          19.0     72.8%     0.7%      20.3%        6.1%
Q4-2025          47.6     71.0%     9.4%      15.4%        3.9%
Q1-2026          71.6     69.4%    11.3%      15.9%        3.2%
Q2-2026         103.0     60.0%    14.9%      21.4%        3.6%
Q3-2026         140.4     60.9%    14.5%      18.9%        5.4%

```

## Figure 6: review mix of merged PRs/LOC, core vs external
```
review mix of MERGED PRs (mature-gated, pooled, FLEET-OPERATOR authors excluded): PR share / LOC share per approval channel
humanRev = reviewer!=author human review; botOnly = AI/CI bot only; selfUnrev/otherUnrev = merged unreviewed

--- sliced by author role ---
period   slice   merged        humanRev         botOnly       selfUnrev      otherUnrev
Q1-2024  ins      15841   70.9/ 65.2%    0.6/  1.0%   24.3/ 29.4%    4.1/  4.5%
Q1-2024  ext      31752   81.1/ 80.3%    0.3/  0.6%   10.5/ 12.0%    7.9/  7.2%
Q4-2025  ins      34682   74.7/ 69.4%    7.9/  9.2%   14.7/ 17.9%    2.6/  3.5%
Q4-2025  ext      47756   84.9/ 76.5%    4.2/  7.2%    5.2/ 11.1%    4.8/  4.7%
Q1-2026  ins      43154   71.7/ 69.0%    9.3/ 11.1%   16.4/ 17.8%    2.4/  2.0%
Q1-2026  ext      58493   83.1/ 78.2%    5.6/  9.1%    5.3/  7.7%    5.5/  4.6%
Q2-2026  ins      48550   69.2/ 63.2%   12.9/ 16.2%   15.3/ 17.8%    2.6/  2.8%
Q2-2026  ext      69005   82.9/ 77.5%    6.8/  9.6%    4.7/  6.9%    5.6/  5.9%
Q3-2026  ins      53769   68.0/ 65.8%   12.7/ 15.1%   16.1/ 16.6%    3.1/  2.2%
Q3-2026  ext      82880   81.2/ 75.1%    7.2/ 10.7%    4.3/  5.7%    7.2/  8.4%

--- sliced by PR AI involvement ---
period   slice   merged        humanRev         botOnly       selfUnrev      otherUnrev
Q1-2024  nonai    47593   77.7/ 74.5%    0.4/  0.7%   15.1/ 18.6%    6.7/  6.2%
Q4-2025  ai        2801   73.3/ 65.2%    9.8/ 16.0%   11.2/ 14.8%    4.7/  3.7%
Q4-2025  nonai    80583   80.9/ 73.6%    5.6/  7.8%    9.0/ 14.0%    3.9/  4.2%
Q1-2026  ai       11888   69.0/ 65.7%   10.8/ 15.5%   14.3/ 12.2%    5.6/  6.1%
Q1-2026  nonai    91697   79.5/ 75.0%    6.7/  9.3%    9.3/ 12.2%    4.2/  3.3%
Q2-2026  ai       22897   71.2/ 65.3%   11.9/ 13.9%   12.4/ 15.8%    4.5/  4.8%
Q2-2026  nonai    96142   78.7/ 72.5%    8.6/ 12.2%    8.2/ 10.7%    4.5/  4.5%
Q3-2026  ai       34310   71.8/ 67.6%   12.1/ 14.7%   11.6/ 13.4%    4.3/  4.1%
Q3-2026  nonai   105554   77.8/ 72.5%    8.4/ 11.8%    7.9/  9.5%    5.9/  6.0%

```

## Attention per line (comments/kLOC primary, bot-clean)
```
attention per line — merged, human-reviewed PRs (pooled)
cohort             PRs     kLOC comments/kLOC window h/kLOC
Q1-2024 all      38703   14,127          3.86         220.9
Q1-2024 ins      12312    4,954          3.41         165.6
Q1-2024 ext      26391    9,173          4.10         250.8
Q4-2025 all      69598   33,817          2.61         192.7
Q4-2025 ins      27601   14,429          2.03         149.4
Q4-2025 ext      41997   19,389          3.03         224.9
Q1-2026 all      84067   49,933          1.98         155.7
Q1-2026 ins      33299   21,726          1.55         114.6
Q1-2026 ext      50768   28,206          2.32         187.3
Q2-2026 all      99296   62,233          1.76         156.2
Q2-2026 ins      37786   26,595          1.42         111.3
Q2-2026 ext      61510   35,638          2.02         189.8
Q3-2026 all     114935   86,121          1.39         160.5
Q3-2026 ins      42215   38,947          1.09          98.8
Q3-2026 ext      72720   47,174          1.65         211.5

comments/kLOC within FIXED size bands (composition-controlled)
band         Q1-2024    Q4-2025    Q1-2026    Q2-2026    Q3-2026
<=10           39.73      33.26      29.04      24.20      25.65
11-100         19.55      15.38      12.90       9.30       7.71
101-1k          8.18       6.05       4.96       3.97       3.26
>1k             1.09       0.96       0.81       0.85       0.72

attention by PR AI involvement (mature merged human-reviewed PRs, pooled, fleet-operator authors excluded)
period   slice      PRs     kLOC  comments/kLOC  first-rev h/kLOC
Q1-2024  nonai    36906   13,458           3.99             104.5
Q4-2025  ai        2052    1,094           1.91              72.4
Q4-2025  nonai    65103   31,391           2.72              97.2
Q1-2026  ai        8189    5,497           1.76              77.0
Q1-2026  nonai    72792   42,045           2.12              81.4
Q2-2026  ai       16275   12,274           1.56              79.5
Q2-2026  nonai    75594   44,829           1.90              89.2
Q3-2026  ai       24611   22,557           1.21              81.9
Q3-2026  nonai    81939   56,729           1.56              98.7

```

## PR fates at matched horizons (w8 primary, w26 sensitivity)
```
--- fates at w8 (matched horizon; immature PRs excluded) ---
cohort                 n  merged% rejected%  limbo%
Q1-2024 all        63087    75.4%     18.1%    6.4%
Q1-2024 ins        19428    81.5%     14.5%    3.9%
Q1-2024 ext        43658    72.7%     19.7%    7.5%
Q1-2024 nonAI      63086    75.4%     18.1%    6.4%
Q4-2025 all       116097    71.8%     18.3%    9.9%
Q4-2025 ins        43125    80.5%     13.9%    5.6%
Q4-2025 ext        71552    66.8%     20.6%   12.6%
Q4-2025 AI          4866    57.6%     31.1%   11.3%
Q4-2025 nonAI     111231    72.4%     17.7%    9.9%
Q1-2026 all       165438    62.6%     24.6%   12.8%
Q1-2026 ins        54677    79.0%     15.1%    5.9%
Q1-2026 ext       108066    54.3%     29.2%   16.5%
Q1-2026 AI         21058    56.5%     28.8%   14.7%
Q1-2026 nonAI     144380    63.5%     23.9%   12.6%
Q2-2026 all       228308    52.1%     29.2%   18.7%
Q2-2026 ins        62839    77.4%     15.9%    6.7%
Q2-2026 ext       163895    42.3%     34.3%   23.4%
Q2-2026 AI         42046    54.5%     28.2%   17.4%
Q2-2026 nonAI     186262    51.6%     29.4%   19.0%
Q3-2026 all       279709    50.0%     28.0%   22.0%
Q3-2026 ins        70426    76.5%     15.9%    7.7%
Q3-2026 ext       204672    40.6%     32.4%   27.1%
Q3-2026 AI         60889    56.3%     24.0%   19.6%
Q3-2026 nonAI     218820    48.2%     29.1%   22.7%
suppressed (n < 20, too few PRs to carry a rate): Q1-2024 AI n=1
note: all = AI + nonAI exactly; all = ins + ext + agent-authored (a Bot has no human author association) — Q1-2024 1, Q4-2025 1420, Q1-2026 2695, Q2-2026 1574, Q3-2026 4611

--- fates at w26 (matched horizon; immature PRs excluded) ---
cohort                 n  merged% rejected%  limbo%
Q1-2024 all        63087    76.3%     20.8%    2.9%
Q1-2024 ins        19428    82.2%     16.4%    1.4%
Q1-2024 ext        43658    73.6%     22.8%    3.5%
Q1-2024 nonAI      63086    76.3%     20.8%    2.9%
Q4-2025 all       116097    72.8%     22.8%    4.3%
Q4-2025 ins        43125    81.2%     16.6%    2.2%
Q4-2025 ext        71552    68.0%     26.4%    5.6%
Q4-2025 AI          4866    58.6%     35.8%    5.6%
Q4-2025 nonAI     111231    73.5%     22.3%    4.3%
Q1-2026 all       165438    63.4%     29.0%    7.6%
Q1-2026 ins        54677    79.5%     17.3%    3.2%
Q1-2026 ext       108066    55.1%     34.9%   10.0%
Q1-2026 AI         21058    57.2%     32.9%    9.8%
Q1-2026 nonAI     144380    64.3%     28.5%    7.3%
Q2-2026 all       168808    52.5%     32.4%   15.1%
Q2-2026 ins        47060    77.5%     17.0%    5.4%
Q2-2026 ext       120548    42.6%     38.5%   18.9%
Q2-2026 AI         29477    54.1%     31.2%   14.6%
Q2-2026 nonAI     139331    52.2%     32.7%   15.2%
suppressed (n < 20, too few PRs to carry a rate): Q1-2024 AI n=1
note: all = AI + nonAI exactly; all = ins + ext + agent-authored (a Bot has no human author association) — Q1-2024 1, Q4-2025 1420, Q1-2026 2695, Q2-2026 1200


```

## Responsiveness to human asks (clean lane identified)
```
unit nonresponse (eq): 31 selected PRs (0.5%) unretrievable at hydration (repos privatized/PRs disabled after the census) — excluded, weights unchanged
unit nonresponse (pps): 27 selected PRs (0.5%) unretrievable at hydration (repos privatized/PRs disabled after the census) — excluded, weights unchanged
conditional responsiveness to HUMAN ASKS (changes-requested or inline comments)
CLEAN lane = no AI-reviewer activity (identified); mixed = descriptive; all-cause = companion only
two designs, one frame: responded% is the EQUAL-PROBABILITY sample share (uniform inclusion — unweighted); post-ask LOC share% is the HT-weighted ratio over the PPS-by-LOC sample (the estimand that design is efficient for)

--- all sampled PRs ---
lane                     PRs responded%   PRs post-ask LOC share%
Q1-2024 CLEAN            379      79.4%   512               44.0%
Q1-2024 CLEAN+nonAI      379      79.4%   512               44.0%
Q1-2024 all-cause       1200      35.4%   951               31.8%
Q4-2025 CLEAN            205      79.5%   296               38.8%
Q4-2025 CLEAN+nonAI      197      80.2%   284               39.0%
Q4-2025 mixed            152      78.3%   225               50.7%
Q4-2025 all-cause       1196      36.3%  1078               37.0%
Q1-2026 CLEAN            196      75.0%   253               54.4%
Q1-2026 CLEAN+AI          29      79.3%    23               24.4%
Q1-2026 CLEAN+nonAI      167      74.3%   230               55.3%
Q1-2026 mixed            144      81.2%   234               73.4%
Q1-2026 all-cause       1190      36.7%  1084               46.3%
Q2-2026 CLEAN            180      85.0%   251               65.3%
Q2-2026 CLEAN+AI          26      84.6%    56               63.9%
Q2-2026 CLEAN+nonAI      154      85.1%   195               65.9%
Q2-2026 mixed            148      77.7%   263               59.1%
Q2-2026 all-cause       1183      38.0%  1117               57.4%
Q3-2026 CLEAN            173      80.9%   263               64.3%
Q3-2026 CLEAN+AI          32      81.2%    62               46.1%
Q3-2026 CLEAN+nonAI      141      80.9%   201               67.4%
Q3-2026 mixed            156      82.7%   241               31.9%
Q3-2026 all-cause       1200      39.0%  1153               38.6%

--- FLEET-OPERATOR authors EXCLUDED (domain estimation, same weights) ---
lane                     PRs responded%   PRs post-ask LOC share%
Q1-2024 CLEAN            372      79.6%   501               43.8%
Q1-2024 CLEAN+nonAI      372      79.6%   501               43.8%
Q1-2024 all-cause       1156      36.2%   926               31.7%
Q4-2025 CLEAN            203      79.3%   283               34.9%
Q4-2025 CLEAN+nonAI      195      80.0%   271               35.1%
Q4-2025 mixed            151      78.1%   220               50.0%
Q4-2025 all-cause       1147      36.6%  1018               35.8%
Q1-2026 CLEAN            189      75.1%   243               44.0%
Q1-2026 CLEAN+AI          28      78.6%    22               25.0%
Q1-2026 CLEAN+nonAI      161      74.5%   221               44.7%
Q1-2026 mixed            144      81.2%   232               73.5%
Q1-2026 all-cause       1130      37.7%  1035               44.8%
Q2-2026 CLEAN            173      84.4%   235               69.4%
Q2-2026 CLEAN+AI          24      83.3%    51               64.4%
Q2-2026 CLEAN+nonAI      149      84.6%   184               71.6%
Q2-2026 mixed            142      76.8%   246               59.1%
Q2-2026 all-cause       1105      38.2%  1003               58.7%
Q3-2026 CLEAN            157      81.5%   248               65.1%
Q3-2026 CLEAN+AI          29      82.8%    58               46.0%
Q3-2026 CLEAN+nonAI      128      81.2%   190               68.3%
Q3-2026 mixed            148      83.8%   227               32.9%
Q3-2026 all-cause       1101      39.5%  1036               39.0%

```

## Adoption event-study (merged kLOC w8 + submitted kLOC in event time)
```
alignable adopters (core, clean pre-period): 2416
outcome A = MERGED kLOC (w8); months after 2026-09 (w8-immature at AS_OF) excluded. outcome B = SUBMITTED kLOC; full window.

=== outcome A: MERGED kLOC (w8) ===

ALL alignable adopters (unbalanced event panel)
event month  authors mean kLOC/mo  median
t-4             2165         2.51    0.00
t-3             2310         2.51    0.00
t-2             2359         2.80    0.00
t-1             2416         3.84    0.05
t+0             2416         7.96    1.70
t+1             2226         8.69    0.90
t+2             2046        10.06    0.71
t+3             1819         9.82    0.44
t+4             1539        11.44    0.28

BALANCED cohort (observed at every offset in [-2..+2]; post-t0 offsets past 2026-09 excluded)
event month  authors mean kLOC/mo  median
t-4             1795         2.56    0.00
t-3             1940         2.59    0.00
t-2             1989         2.90    0.00
t-1             1989         3.72    0.07
t+0             1989         8.09    1.75
t+1             1989         8.74    0.95
t+2             1989        10.06    0.72
t+3             1762         9.82    0.44
t+4             1482        11.59    0.27

FULLY-MATURE balanced cohort (t0 <= 2026-07: every offset in [-2..+2] w8-mature)
event month  authors mean kLOC/mo  median
t-4             1795         2.56    0.00
t-3             1940         2.59    0.00
t-2             1989         2.90    0.00
t-1             1989         3.72    0.07
t+0             1989         8.09    1.75
t+1             1989         8.74    0.95
t+2             1989        10.06    0.72
t+3             1762         9.82    0.44
t+4             1482        11.59    0.27

=== outcome B: SUBMITTED kLOC (all PRs created in the month; no censoring, full window through 2026-09) ===

ALL alignable adopters (unbalanced event panel)
event month  authors mean kLOC/mo  median
t-4             2165         3.39    0.00
t-3             2310         3.56    0.00
t-2             2359         4.14    0.04
t-1             2416         5.42    0.23
t+0             2416        12.73    3.91
t+1             2226        12.79    2.05
t+2             2046        13.75    1.65
t+3             1819        13.81    1.26
t+4             1539        16.01    0.84

BALANCED cohort (observed at every offset in [-2..+2])
event month  authors mean kLOC/mo  median
t-4             1795         3.47    0.00
t-3             1940         3.69    0.00
t-2             1989         4.22    0.05
t-1             1989         5.27    0.25
t+0             1989        12.94    4.03
t+1             1989        12.78    2.06
t+2             1989        13.77    1.67
t+3             1762        13.79    1.27
t+4             1482        16.10    0.82

t0 <= 2026-07 cohort (same authors as fully-mature merged panel)
event month  authors mean kLOC/mo  median
t-4             1795         3.47    0.00
t-3             1940         3.69    0.00
t-2             1989         4.22    0.05
t-1             1989         5.27    0.25
t+0             1989        12.94    4.03
t+1             1989        12.78    2.06
t+2             1989        13.77    1.67
t+3             1762        13.79    1.27
t+4             1482        16.10    0.82

```

## Code churn: within-org adoption contrast + calendar sensitivity
```
code churn, WITHIN-ORG ADOPTION CONTRAST on TRACEABLE adoption (an evidence floor): per org, deleted:added at its highest-adoption quarter vs its lowest, endpoints from Q4-2025..Q3-2026 only (the 2024 baseline's zero is by construction — a low endpoint there would contrast marker availability, not adoption); same-quarter-trimmed merge windows (capped sides; org-quarters qualify at >= 20 PRs)
external reference, NOT a replication target (different population): Faros's broad-industry report has this multiple at ~x9.6 (+861%)
orgs contrasted: 157 — attrition: 170 orgs with >= 1 qualifying era quarter, 158 with >= 2, minus 1 with zero adoption spread and 0 with an undefined/zero endpoint ratio; cross-quarter merges trimmed: 29814
geomean churn multiple (high/low adoption): 0.81 [0.72,0.92]  median 0.76  churn rose in 51/157 orgs (32%)
median adoption spread low->high: 22pp; multiples pool adds/dels across each org's population repos

code churn, CALENDAR-TREND SENSITIVITY (fixed quarters and PR-level arms — a different cut than the within-org adoption contrast above, and not comparable to any external figure). Same-quarter-trimmed merge windows. CW = contributor-weighted mean of per-repo deleted:added (capped sides, >= 5 PRs/repo, 95% CI over repos); pooled = raw ratio of totals; x2024 = pooled ratio vs the same-arm pooled 2024 baseline
period   arm     repos   CW del:add [95% CI]     PRs  pooled  capped  medPR  del>add   x2024
Q1-2024  all       408   0.553 [0.485,0.629]   48834   0.554   0.514  0.470    14.8%    1.00
Q1-2024  nonAI     408   0.553 [0.487,0.630]   48834   0.554   0.514  0.470    14.8%    1.00
Q4-2025  all       698   0.520 [0.452,0.614]   86456   0.637   0.453  0.390    15.2%    1.15
Q4-2025  AI         74   0.443 [0.298,0.619]    2916   0.391   0.390  0.190    12.1%     nan
Q4-2025  nonAI     681   0.524 [0.458,0.622]   83540   0.644   0.455  0.400    15.4%    1.16
Q1-2026  all       828   0.467 [0.424,0.517]  111756   0.384   0.404  0.286    13.7%    0.69
Q1-2026  AI        314   0.490 [0.351,0.717]   13042   0.420   0.399  0.200    12.2%     nan
Q1-2026  nonAI     759   0.465 [0.420,0.514]   98714   0.378   0.405  0.303    13.9%    0.68
Q2-2026  all       918   0.435 [0.386,0.494]  139640   0.373   0.341  0.170    11.0%    0.67
Q2-2026  AI        453   0.345 [0.305,0.389]   27853   0.287   0.337  0.144     9.8%     nan
Q2-2026  nonAI     819   0.432 [0.380,0.492]  111787   0.421   0.343  0.179    11.3%    0.76
Q3-2026  all       787   0.425 [0.352,0.524]  165524   0.418   0.304  0.125     9.0%    0.76
Q3-2026  AI        463   0.279 [0.250,0.312]   38980   0.672   0.313  0.124     8.6%     nan
Q3-2026  nonAI     718   0.475 [0.369,0.636]  126544   0.334   0.300  0.125     9.1%    0.60
2024 caption: detector-validity baseline and review-practice control, not an AI-usage estimate; AI arm has no 2024 baseline by construction (and the 2024 baseline is excluded from the adoption contrast above)

```

