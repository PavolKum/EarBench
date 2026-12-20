"""Blind ABX and rating scorer. Python 3.10+ and the standard library."""
import argparse
import json
import random
from collections import Counter
from pathlib import Path
from statistics import mean

RATES = [32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 192]
STARTS = [6, 17, 40, 74, 94, 105, 134, 148]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def design(rng):
    blocks = [[], [], [], []]
    groups = []
    for track in range(1, 9):
        for j, start in enumerate(STARTS):
            quality = RATES + [999, 0]
            preference = RATES + [999]
            rng.shuffle(quality)
            rng.shuffle(preference)
            groups.append([track, start, quality, preference])
            for rate in RATES + ([0] if j % 2 == 0 else []):
                first = rng.choice([999, rate or 999])
                blocks[j // 2].append([track, start, rate, rng.choice('AB'), first])
    rng.shuffle(groups)
    for block in blocks:
        rng.shuffle(block)
    return dict(abx=sum(blocks, []), groups=groups)


def validate(key):
    expected = {(t, s, r) for t in range(1, 9) for j, s in enumerate(STARTS)
                for r in RATES + ([0] if j % 2 == 0 else [])}
    require(len(key['abx']) == 800 and len(key['groups']) == 64, 'Incomplete key')
    for i, (t, s, r, answer, first) in enumerate(key['abx']):
        require((t, s, r) in expected and answer in ('A', 'B')
                and first in (999, r or 999), 'Invalid or duplicate ABX trial')
        require(STARTS.index(s) // 2 == i // 200, 'Trial in wrong block')
        expected.remove((t, s, r))
    cells = {(t, s) for t in range(1, 9) for s in STARTS}
    for t, s, quality, preference in key['groups']:
        require((t, s) in cells and sorted(quality) == [0] + RATES + [999]
                and sorted(preference) == RATES + [999], 'Invalid rating group')
        cells.remove((t, s))


def match(key, text):
    validate(key)
    picks = ''.join(text.split())
    require(len(picks) == 800 and set(picks) <= set('AB'), 'Expected 800 A/B choices')
    hits, tracks = Counter(), Counter()
    for pick, (t, _, r, answer, _) in zip(picks, key['abx'], strict=True):
        hits[r] += pick == answer
        if r:
            tracks[t] += pick == answer
    total = sum(tracks.values())
    return dict(correct=total, attempted=768, percent=round(100*total/768, 1),
                hits_per_64={r: hits[r] for r in RATES},
                per_recording=[tracks[i] for i in range(1, 9)],
                sham_matches=hits[0], switches=sum(x != y for x, y in zip(picks, picks[1:])))


def ratings(key, text, mode):
    validate(key)
    col = {'fidelity': 2, 'preference': 3}[mode]
    rows = [tuple(map(int, line.split())) for line in text.strip().splitlines()]
    require(len(rows) == 64, 'Expected 64 groups')
    values = []
    for row, group in zip(rows, key['groups'], strict=True):
        require(all(0 <= n <= 100 for n in row), 'Scores must be 0 to 100')
        values.append(dict(zip(group[col], row, strict=True)))
    return dict(means={r: round(mean(row[r] for row in values), 2) for r in values[0]},
                original_wins={r: sum(row[999] > row[r] for row in values) for r in values[0]},
                ties={r: sum(row[999] == row[r] for row in values) for r in values[0]},
                original_top=sum(row[999] == max(row.values()) for row in values),
                repeated_row=max(Counter(rows).values()),
                repeated_set=max(Counter(tuple(sorted(row)) for row in rows).values()),
                perfect_by_position=[col.count(100) for col in zip(*rows)])


def demo():
    rng = random.Random(1901)
    key = design(rng)
    # A simulated listener guesses above 40. Never mix these with measured results.
    answers = ''.join(k[3] if k[2] in (32, 40) else rng.choice('AB') for k in key['abx'])
    return match(key, answers)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['demo', 'abx', 'fidelity', 'preference'])
    parser.add_argument('files', nargs='*', type=Path)
    args = parser.parse_args()
    if args.mode == 'demo' and not args.files:
        output = {'synthetic_demo': demo()}
    elif args.mode != 'demo' and len(args.files) == 2:
        key, answers = [p.read_text(encoding='utf-8-sig') for p in args.files]
        run = json.loads(key)
        output = match(run, answers) if args.mode == 'abx' else ratings(run, answers, args.mode)
    else:
        parser.error('Use demo alone or MODE KEY.json ANSWERS.txt')
    print(json.dumps(output, indent=2))
