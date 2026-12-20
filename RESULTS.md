# Results · EarBench AAC 01

**Astra matched 507 of 768 trials. Guessing would average 384.** At the five highest rates combined, it matched 150 of 320. Guessing would average 160 there. Most of the signal came from the more heavily compressed clips.

[Overview](README.md) · [Methods](METHODS.md) · [Interactive results](index.html)

## Primary outcome

| Session | 32–40 /128 | 48–80 /256 | 96 /64 | 112–192 /320 | Correct /768 | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| Chance | 64 | 128 | 32 | 160 | 384 | 50.0% |
| Astra | 125 | 195 | 37 | 150 | 507 | 66.0% |
| Neon | 112 | 141 | 30 | 157 | 440 | 57.3% |
| Hydrogen | 72 | 124 | 23 | 172 | 391 | 50.9% |
| Helium | — | — | — | — | — | Missing |

Removing 32 and 40 kbps leaves Astra at 382/640, Neon at 328/640 and Hydrogen at 319/640. The chance baseline for this subset is 320. The isolated 96 kbps dip that motivated the study did not repeat consistently.

| Session | One-sided chance p, adjusted for 3 | Accuracy after dropping any one recording | A/B switches /799 | Sham labels matched /32 |
|---|---:|---:|---:|---:|
| Astra | 7.15 × 10⁻¹⁹ | 64.9–67.6% | 516 | 11 |
| Neon | 9.03 × 10⁻⁵ | 56.5–58.6% | 696 | 9 |
| Hydrogen | 0.959 | 50.0–51.6% | 672 | 21 |

The hidden answers switched 412 times. Always choosing A scores 388/768. Alternating from A across all 800 positions scores 359/768 after dropping shams. Alternating from B scores 409/768. These baselines show why the response pattern matters even when the headline score is above 50%. The p values assess guessing on this key under the conditions in [Methods](METHODS.md). They do not test differences between models.

## All twelve rates

Correct matches out of 64. The last two columns give Astra’s mean reference fidelity and unreferenced preference on their separate 0–100 scales. These ratings do not contribute to accuracy.

| AAC kbps | Astra | Neon | Hydrogen | Astra fidelity | Astra preference |
|---:|---:|---:|---:|---:|---:|
| 32 | 64 | 62 | 41 | 38.83 | 34.20 |
| 40 | 61 | 50 | 31 | 58.73 | 50.08 |
| 48 | 54 | 30 | 30 | 76.66 | 61.86 |
| 56 | 53 | 41 | 26 | 84.75 | 71.81 |
| 64 | 43 | 35 | 32 | 90.70 | 76.97 |
| 80 | 45 | 35 | 36 | 94.55 | 80.44 |
| 96 | 37 | 30 | 23 | 98.00 | 84.08 |
| 112 | 27 | 28 | 36 | 99.08 | 85.19 |
| 128 | 29 | 30 | 28 | 99.31 | 85.42 |
| 144 | 34 | 31 | 36 | 99.47 | 85.91 |
| 160 | 27 | 38 | 35 | 99.38 | 85.66 |
| 192 | 33 | 30 | 37 | 99.36 | 85.50 |

Astra’s hidden original averaged 99.70 for fidelity and 85.73 for preference. At 192 kbps, 51 of 64 preference judgments tied the original. This is compatible with score saturation.

## Other rating profiles

Each cell gives mean fidelity / mean preference across 64 excerpts. The filtered anchor appeared only in fidelity. Listeners used the scales differently, so compare trends within a column.

| Target | Neon | Hydrogen | Helium |
|---|---:|---:|---:|
| 32 kbps | 26.62 / 29.77 | 75.33 / 57.00 | 59.55 / 78.06 |
| 40 kbps | 45.56 / 36.67 | 80.83 / 64.02 | 69.28 / 78.89 |
| 48 kbps | 82.39 / 80.70 | 79.47 / 70.98 | 94.39 / 83.66 |
| 56 kbps | 93.70 / 87.39 | 75.86 / 72.42 | 100 / 84.47 |
| 64 kbps | 92.36 / 86.56 | 76.08 / 71.62 | 100 / 84.27 |
| 80 kbps | 93.61 / 87.25 | 76.45 / 73.33 | 100 / 84.48 |
| 96 kbps | 94.08 / 86.73 | 78.33 / 71.08 | 100 / 84.52 |
| 112 kbps | 93.91 / 87.80 | 75.39 / 73.20 | 100 / 84.36 |
| 128 kbps | 93.94 / 88.22 | 76.39 / 71.50 | 99.34 / 84.39 |
| 144 kbps | 94.27 / 87.27 | 79.67 / 72.34 | 100 / 84.23 |
| 160 kbps | 93.25 / 85.11 | 77.42 / 73.81 | 100 / 83.97 |
| 192 kbps | 92.89 / 87.64 | 78.55 / 73.00 | 100 / 84.23 |
| Original | 93.02 / 86.55 | 81.53 / 72.72 | 100 / 84.03 |
| Anchor | 32.62 / — | 79.94 / — | 60.88 / — |

Astra’s filtered anchor averaged 50.98.

## Quality controls

Counts across 64 groups. “Set” is the maximum number of groups with the same scores after sorting. “First” permits ties. “Sole first” requires the hidden original to beat every other candidate.

| Session | Original beats anchor | First | Sole first | Fidelity set | Preference set |
|---|---:|---:|---:|---:|---:|
| Astra | 62 | 52 | 1 | 1 | 1 |
| Neon | 61 | 7 | 7 | 56 | 16 |
| Hydrogen | 35 | 5 | 5 | 59 | 19 |
| Helium | 57 | 64 | 0 | 40 | 28 |

- **Astra** put the hidden original at the top 52 times, usually tied. These ratings cannot replace discrimination trials.
- **Neon** assigned 100 to candidate C in 43 of 64 groups. Its fine rankings deserve caution.
- **Hydrogen** returned the same 14 scores in the same order in 59 groups. Its separate pitch check was 11/12.
- **Helium** reported unavailable audio in ABX. A separate retry scored 10/12 pitch directions and gave 575 of 576 AAC clips from 56 kbps upward a perfect 100. This leaves its ABX performance unknown.

The audio audit found one anchor almost indistinguishable from the original in the waveform comparison. Excluding that group leaves 62, 61, 34 and 57 strict wins out of 63 in the table’s order. The primary score uses no anchors. All 768 scored X clips matched their keyed side by waveform distance. All 800 level spreads were below 0.01 dB.

## Run accounting

Three complete ABX files including shams (2,400 choices), four fidelity files (3,584 ratings) and four preference files (3,328 ratings) give **9,312 recorded responses** of 10,112 planned. They are not 9,312 independent trials. Calibration and superseded attempts are excluded.

Astra resumed at 776 with its earlier choices preserved. Hydrogen’s first ABX file had 894 choices and was rejected without truncation. Its replacement used validated batches of ten. Helium’s first fidelity attempt stopped after two groups and was replaced. Its missing ABX file contributes neither a zero nor an estimate.

**Human reference** · In a separate A/B test on one song, one listener picked the lossless clip **23 of 30** times. Chance predicts 15.

## Earlier pilots

These were separate tasks and helped choose the ladder. A/B asks which file is original. Rankings count candidate pairs ordered by nominal bitrate with the original highest, so pairs within one ranking are dependent. Neither is pooled with ABX.

| Task | Astra Low | Neon Low |
|---|---:|---:|
| Original identification, 32–128 | 105/144 | 101/144 |
| Expanded identification, 32–112 | 209/256 | 169/256 |
| Nine-way ordering, 32–112 plus original | 514/576 | 391/576 |
| Same orderings, restricted to 80 and above | 56/96 | 53/96 |
| Nine-way ordering, 64–192 plus original, two rounds | 736/1,152 | 614/1,152 |
| Same upper orderings, restricted to 128 and above | 182/320 | 161/320 |

Astra Medium’s initial 103/144 followed exposure to an earlier scoring screen. A fresh-material Medium pilot at 80, 96 and 112 kbps yielded 14, 16 and 15 correct out of 32 respectively. These pilots do not support a comparison of reasoning settings.
