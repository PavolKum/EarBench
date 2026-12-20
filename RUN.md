# Run an independent round

## Check the report first

Download the source ZIP, extract it, then open **index.html**. Select a model to see the score and a bitrate to compare the counts. The CSV button exports the 12 reported ABX rows. Everything works offline.

From the extracted folder with Python 3.10 or later, run the following.

```sh
python verify.py
python -m unittest
python score.py demo
```

The first command cross-checks the report against the results tables, totals by recording, adjusted chance probabilities and leave-one-out ranges. The second runs scorer tests. The last simulates an observer with a fixed seed and prints a JSON result labelled synthetic_demo. This simulation never enters the findings.

## Create audio

Only the generator needs NumPy, SciPy, FFmpeg and ffprobe. Use an FFmpeg build with the native AAC encoder. With the two executables on PATH, install the tested numerical packages if needed.

```sh
python -m pip install -r requirements.txt
python synthetic.py private/demo
```

The synthetic smoke test uses generated tones and noise. The input and shuffling seeds are fixed. It takes about three minutes on the test workstation. Allow 2 GB of free space. Outputs are local. Existing pack folders are refused. An interrupted pack without a key is incomplete. Use a new folder for the retry. Never score listeners using the synthetic smoke test as evidence of music perception.

For an actual study, choose eight recordings you can use, each in stereo 44.1 kHz PCM WAV or FLAC, with non-silent audio at every [excerpt offset](METHODS.md) and at least 151 seconds of material. Replace the example filenames below with your own.

```sh
python make_pack.py private/round1 01.flac 02.flac 03.flac 04.flac 05.flac 06.flac 07.flac 08.flac
```

A fresh private seed drives candidate order, labels and dither. The operator keeps key.json and the source files private. The key records the seed, measured bitrates and encoder version. Use --seed with the same integer, input order and software to replay a new pack. Never disclose a seed before responses are locked. The original study used independent unrecorded random draws, so these instructions cannot recreate its exact material.

## Collect answers

Use a fresh session per listener and task, record the exact model and settings, and test that the listener actually receives audio. Stop and record missing if the interface only supplies transcripts. Keep keys, previous responses, scores and non-audio information out of that session. Give listeners only their numbered WAVs. Deliver the same order within each comparison. Archive each run independently.

The following prompts standardize future runs. They describe the original tasks and are not a verbatim transcript of every session.

**ABX**

> Listen to each numbered file in order. It contains A, B and X. Which source matches X? Answer A or B. Guess if uncertain. Use only the audio. Do not inspect samples or metadata or compute features. Stop if the audio is missing.

Collect 800 letters, no numbering. Check the count at each batch boundary. Files 000–799 include anonymous controls. A human can use [listen.html](listen.html) with the 800 files in the abx folder. The player plays each file once per pass. Save answers before closing. Resume from the saved file with the same pack only. A partial response contains no pack identifier. Audio alone takes 126 minutes 40 seconds. Take breaks between blocks.

**Fidelity**

> For each group listen to R, then A through N. Rate each candidate’s fidelity to R from 0 to 100. Use 100 for indistinguishable and 0 for completely degraded. Allow ties. Return one row of 14 integers in presentation order. Stop if the audio is missing.

**Preference**

> For each group listen to A through M. Rate how much you like the sound of each version from 0 to 100, higher for more preferred. Allow ties. Return one row of 13 integers in presentation order. Stop if the audio is missing.

For both rating tasks collect 64 rows from groups 00–63 with spaces between integers. Do not show earlier ratings, correct answers or hypotheses between tasks.

## Score after locking the responses

```sh
python score.py abx private/round1/key.json private/matches.answers
python score.py fidelity private/round1/key.json private/fidelity.answers
python score.py preference private/round1/key.json private/preference.answers
```

The scorer prints JSON. Label 999 is the original. Zero denotes the filtered anchor in fidelity or a sham in matching. Hits per rate have denominator 64. Track totals have denominator 96. Check response alternation, shams, repeated rows, ties and position preferences before interpreting a score. Never truncate an oversized file or choose an alignment using the key. Retain all attempts. Record retry rules and planned analysis before listening.
