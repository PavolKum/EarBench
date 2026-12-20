# Protocol · EarBench 01

**Question.** Can a model match a short music excerpt to its original or to an AAC version when the labels are hidden? This is an exploratory test of an end-to-end file input path. It does not isolate a model’s auditory encoder.

[Overview](README.md) · [Results and controls](RESULTS.md) · [Run instructions](RUN.md)

## Study design

The listening sessions ran on 19 December 2026. Astra, Neon, Hydrogen and Helium are the session labels used in the experiment. All four were set to low reasoning for the main round. Model snapshot identifiers, decoding settings and internal audio preprocessing were not independently verified. These numbers characterize these sessions and cannot establish a durable provider ranking.

Eight recordings supplied eight three-second excerpts each, starting at 6, 17, 40, 74, 94, 105, 134 and 148 seconds. Some recordings are related versions. The sources were local FLAC and WAV files. A lossless container cannot prove the mastering history. The same 64 excerpts recur across rates, tasks and listeners. All listeners in a given task used the same shuffled material.

| Task | Information given | Response | Count per completed session |
|---|---|---|---:|
| ABX matching | A, B and X in one WAV | A or B, guess if unsure | 768 scored + 32 shams |
| Fidelity | Explicit reference R, then A–N | 0–100 per candidate, ties allowed | 64 × 14 |
| Preference | A–M without a named reference | 0–100 per candidate, ties allowed | 64 × 13 |

Separate model sessions handled each task. Listeners were instructed to use the supplied audio, keep answers in order and avoid the key, metadata, signal analysis and other results. The operator scored responses separately. Audio receipt is partly self-reported. Context management, delivery method and batch size varied. One session explicitly reported unavailable audio. Reference ratings adapt the idea of hidden references and anchors. No standardized human listening test was performed.

## Signal path

1. Encode each full recording independently at 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160 and 192 kbps using FFmpeg’s native AAC-LC encoder. These are nominal stereo targets at 44.1 kHz. The generation code checks whole-file mean bitrate within 12% of the target. It does not measure a constant instantaneous rate.
2. Decode original and AAC to 24 kHz mono floating point using FFmpeg. Extract matching time windows. Filter a copy of the decoded original with a forward-backward 12th-order Butterworth low-pass at 3.5 kHz for the fidelity anchor.
3. Apply 240-sample linear fades on both ends, normalize each excerpt to unit RMS and use a shared gain for each group. Target RMS is 10% of full scale, reduced if necessary to keep the peak at or below 94%. Add independent triangular dither spanning ±1 quantization step, then round to signed 16-bit PCM.
4. For ABX, randomly place the original and the chosen AAC version in A and B. Independently sample a fair A/B label to choose the source for X. Dither X separately. Concatenate A, B and X with 250 ms silent gaps. The file lasts 9.5 seconds. The 32 controls use the original in all three slots with independent dither and arbitrary answer labels.
5. For each recording, include one control at offsets 6, 40, 94 and 134 seconds. Divide trials into four shuffled blocks by successive pairs of offsets. Each block contains 192 comparisons and eight controls. Separately shuffle rating groups and candidate order. Fidelity includes the 12 encodes, a hidden original and the anchor. Preference removes the anchor and explicit reference.

## Scoring and interpretation

**Score = 100 × correct ABX matches / 768**, rounded once to one decimal place. Each of the 12 rates contributes equally. Chance averages 384 correct and 100% requires 768. No scoring weights were fitted. A change to the catalog, bitrate ladder, input path or task creates a new edition. A preference for an encode, an ability to match it, and a high fidelity score answer different questions.

All format-complete ABX runs appear, including those with suspicious patterns. We revised the original reporting rule after observing that both Neon and Hydrogen alternated frequently. No performance threshold removes a low result. Replacements, incomplete runs and diagnostics are documented in [Results](RESULTS.md). The groupings and checks were exploratory, chosen after seeing data.

For each complete run we report the number of changes between consecutive answers across all 800 positions, and matches to the arbitrary sham labels. A high switch count is a warning about strategy. A sham match is not an audible success. For ratings we count repeated rows both in their original order and after sorting while retaining duplicates. Sorting detects reuse of a set of scores even when assigned to different slots. A ceiling can cause repeats too.

The exact one-sided chance calculation conditions on a fixed sequence of guesses independent of the hidden fair labels. Sum the binomial probabilities from the observed number correct through 768 with probability 0.5. This tests that narrow guessing model. It does not require the guesses themselves to be evenly balanced, but label leakage or predictable assignment would break the interpretation. Multiply by three for the three aggregate ABX comparisons, capped at one. No significance claims are made for individual rates or post-hoc bands. The leave-one-recording-out range describes sensitivity to this catalog, not a population confidence interval.

## Limits of replication

The label audit checks whether each X waveform is closer in mean squared sample error to the side named by the key. It is an engineering check and never a model score. A program reading samples can solve this task, which is why listening sessions must exclude computation over the audio. Independent dither prevents byte equality but cannot rule out representation matching.

One run per listener, related recordings, shared orders and 24 kHz mono input limit generalization. There is no matched human cohort. No hearing age, clinical inference, Bluetooth claim or universal transparency threshold follows. A stronger replication would predeclare inclusion rules, rotate order independently across runs, hold out recordings, confirm input delivery in every session and report results per run.

The original recordings, keys and individual responses remain private. Public aggregate tables support arithmetic checks. Exact replay and independent rescoring of the original answers require the private material. The supplied generator builds a new pack using the same design with a fresh seed.

## Human listening reference

The human figures come from one listener’s three saved A/B sessions on 15 March 2026. The external references below provide context only. No population average or hearing age was estimated.

### How the listener was tested

Each round played two versions of the same passage in random order. The listener chose the lossless source, could replay the pair, and received feedback immediately. Each session stepped through ten AAC targets in ascending order. The three overlapping passages from one song began at 13, 15 and 17 seconds and lasted 10, 10 and 5 seconds respectively. The sessions scored 8, 9 and 6 out of 10. The player used 44.1 kHz output and 30 ms fades. The logs do not establish the playback device or Bluetooth codec. The surviving five-second AAC files were about 16 ms longer than the reference. Level matching was not enforced.

| Target kbps | 64 | 80 | 96 | 112 | 128 | 160 | 192 | 224 | 256 | 320 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Correct out of 3 | 3 | 3 | 3 | 2 | 3 | 2 | 2 | 2 | 2 | 1 |

Across all ten rates the listener scored **23/30**. The chart uses only the four rates shared with the earlier AI A/B pilot. One human answer moves a point by 33 percentage points. Lines connect observations and do not estimate a threshold.

### Which model results are comparable?

| Pick the original | 64 | 80 | 96 | 112 | Shared total |
|---|---:|---:|---:|---:|---:|
| Human | 3/3 | 3/3 | 3/3 | 2/3 | 11/12 |
| Astra | 25/32 | 21/32 | 20/32 | 21/32 | 87/128 |
| Neon | 18/32 | 18/32 | 21/32 | 17/32 | 74/128 |

The December A/B pilot used four three-second excerpts per recording across eight recordings, at 24 kHz mono. The task was the same, but the material, playback and repetition differed. The main ABX score asks which source matches a third clip and excludes the human data. Both tasks have a 50% guessing baseline. There was no matched human ABX group.

### Further reading

- [ITU-R BS.1116](https://www.itu.int/rec/R-REC-BS.1116/en) describes controlled listening tests for subtle audio impairments. This informal pilot did not follow that standard.
- [Martin et al., AES Convention 141, paper 9653 (2016)](https://aes.org/publications/elibrary-page/?id=18457) studied a different MP3 task and discussed experience, genre and age as potential influences.
- [ISO 7029:2017](https://www.iso.org/standard/42916.html) describes age-related hearing thresholds by frequency. These do not convert AAC matching accuracy into years.
