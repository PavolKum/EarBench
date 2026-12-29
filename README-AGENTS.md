# EarBench · Full guide for agents and readers

[One-minute overview](README.md) · [Eight-card story](https://pavolkum.github.io/EarBench/wrapped.html)

[![Astra 66.0%, Neon 57.3%, Hydrogen 50.9%. Chance 50%.](cover.svg)](https://pavolkum.github.io/EarBench/)

**Astra matched all 64 clips at 32 kbps. At 112–192 kbps it matched 150 of 320, where guessing would average 160.** The bitrate mix matters as much as the headline number.

[**Explore the interactive benchmark ↗**](https://pavolkum.github.io/EarBench/) · [Results and controls](RESULTS.md) · [Methods](METHODS.md) · [Run your own test](RUN.md)

## What does a match mean?

Hear A, hear B, then hear X. One of the first two comes from the original recording. The other has passed through AAC compression. Which one matches X?

The score is the percentage of correct matches over 768 blind trials. The 12 target bitrates carry equal weight. Another 32 identical-source controls stay outside the score. We tested sound quality and preference separately.

## Read the result in context

- **Astra** made 123 more matches than a coin flip predicts. Its biggest advantage came on heavily compressed music.
- **Neon** made 56 extra matches. Just two rates, 32 and 40 kbps, account for 48 of them.
- **Hydrogen** made seven extra matches. It and Neon frequently alternated answers.
- **Helium** reported unavailable audio during matching. Its separate quality ratings cannot fill that gap.

This is a pilot on eight recordings, including related versions. The names identify the tested sessions. The experiment measures one input path at 24 kHz mono. It cannot establish human hearing age, a universal transparency threshold or a ranking of model families.

## Check the scores locally

Download and extract the source archive. Open **index.html** in a browser to explore every bitrate and export counts as CSV. From the extracted folder, use Python 3.10+ for the following commands. No packages, network connection or API credentials are required.

```sh
python verify.py
python -m unittest
python score.py demo
```

The verifier checks the published aggregates. The demo uses a seeded simulated listener. To build all 2,592 audio files with generated material or your own music, follow [Run your own test](RUN.md). Only the optional audio builder needs additional software.

## Reproducibility

This release includes aggregate results, the scoring code, the test design and a synthetic generator. The original music, private answer keys and individual responses are excluded. You can audit the arithmetic and run a new study. An independent replay of the December 19 session would require the original material.

| Component | Tested on 20 December 2026 |
|---|---|
| Scorer and report checks | Python 3.14.3 on Windows |
| Optional pack generation | FFmpeg and ffprobe 8.0.1, NumPy 2.4.6, SciPy 1.18.0 |
| Offline report and human player | Edge 159, desktop and narrow viewports |

[Licence](LICENSE) · [Provenance](NOTICE.md)
