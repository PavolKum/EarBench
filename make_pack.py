"""Build a new, independent listening pack from eight local stereo recordings."""
import argparse
import json
import random
import secrets
import subprocess
import tempfile
import wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfiltfilt
from score import RATES, STARTS, design, validate, require

HZ = 24000


def run(program, *args):
    return subprocess.check_output([program, '-v', 'error', *args])


def probe(path):
    data = run('ffprobe', '-select_streams', 'a:0', '-show_streams', '-of', 'json', path)
    stream = json.loads(data)['streams'][0]
    require((stream['sample_rate'], stream['channels']) == ('44100', 2),
            'Use 44.1 kHz stereo input')
    return stream


def decode(path):
    data = run('ffmpeg', '-nostdin', '-xerror', '-i', path, '-map', '0:a:0',
               '-ar', str(HZ), '-ac', '1', '-f', 'f32le', '-')
    return np.frombuffer(data, dtype='<f4')


def excerpt(x, start):
    a = x[start*HZ:(start+3)*HZ].astype(float)
    require(a.size == 3*HZ and np.isfinite(a).all() and a.std() >= .001,
            f'Short or silent excerpt at {start} s')
    fade = np.linspace(0, 1, 240)
    a[:240] *= fade
    a[-240:] *= fade[::-1]
    return a / np.sqrt(np.mean(a*a))


def ladder(source, work):
    stream = probe(source)
    require(stream['codec_name'] in ('flac','alac') or
            stream['codec_name'].startswith('pcm_'), 'Use lossless originals')
    raw = decode(source)
    low = sosfiltfilt(butter(12, 3500, fs=HZ, output='sos'), raw)
    groups = {s: {999: excerpt(raw,s), 0: excerpt(low,s)} for s in STARTS}
    actual = {}
    for rate in RATES:
        path = work / f'{rate}.m4a'
        run('ffmpeg', '-nostdin', '-n', '-xerror', '-i', source, '-map', '0:a:0',
            '-map_metadata', '-1', '-c:a', 'aac', '-profile:a', 'aac_low',
            '-b:a', f'{rate}k', path)
        stream = probe(path)
        actual[rate] = int(stream['bit_rate']) / 1000
        require(stream['profile']=='LC' and abs(actual[rate]/rate-1)<=.12,
                f'Unexpected encode at {rate} kbps')
        x = decode(path)
        require(abs(len(x)-len(raw)) <= 1024, 'Duration mismatch')
        for s in STARTS:
            groups[s][rate] = excerpt(x,s)
    return groups, actual


def save(path, items):
    samples = [v.tobytes() for v in items]
    require(len(set(samples)) == len(samples), 'Duplicate PCM')
    with wave.open(str(path), 'wb') as f:
        f.setparams((1,2,HZ,0,'NONE',''))
        f.writeframes(bytes(12000).join(samples))


def write_group(folder, key, track, start, group, noise):
    gain = 32767*min(.1, .94/max(np.max(abs(x)) for x in group.values()))

    def pcm(r):
        x = np.rint(group[r]*gain + noise.triangular(-1,0,1,3*HZ))
        require(np.isfinite(x).all() and np.max(abs(x))<32767, 'Clipped PCM')
        return x.astype('<i2')

    for i,(t,s,r,answer,first) in enumerate(key['abx']):
        if (t,s) != (track,start):
            continue
        sides = [first, (r or 999) if first==999 else 999]
        target = sides[0] if answer == 'A' else sides[1]
        items = [pcm(k) for k in sides+[target]]
        rms = np.sqrt(np.mean(np.square(np.asarray(items, dtype=float)), axis=1))
        require(20*np.log10(max(rms)/min(rms)) < .01, 'Level mismatch')
        save(folder/'abx'/f'{i:03}.wav', items)
    i = next(i for i,k in enumerate(key['groups']) if k[:2]==[track,start])
    save(folder/'fidelity'/f'{i:02}R.wav', [pcm(999)])
    for col,name in [(2,'fidelity'),(3,'preference')]:
        for letter,r in zip('ABCDEFGHIJKLMN',key['groups'][i][col]):
            save(folder/name/f'{i:02}{letter}.wav', [pcm(r)])


def build(sources, output, seed):
    require(len(sources)==8 and len({p.resolve() for p in sources})==8,
            'Supply eight distinct paths')
    key = design(random.Random(seed))
    validate(key)
    key['seed'] = seed
    key['encoder'] = subprocess.check_output(['ffmpeg','-version'],text=True).split()[2]
    key['measured_kbps'] = []
    noise = np.random.default_rng(seed)
    output.mkdir(parents=True, exist_ok=False)
    for name in ['abx','fidelity','preference']:
        (output/name).mkdir()
    for track,source in enumerate(sources,1):
        print(f'Building recording {track} of 8',flush=True)
        with tempfile.TemporaryDirectory() as work:
            groups, actual = ladder(source,Path(work))
        key['measured_kbps'].append(actual)
        for start,group in groups.items():
            write_group(output,key,track,start,group,noise)
    for name,n in [('abx',800),('fidelity',960),('preference',832)]:
        require(len(list((output/name).glob('*.wav')))==n, 'Incomplete pack')
    (output/'key.json').write_text(json.dumps(key),encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('tracks', nargs=8, type=Path)
    parser.add_argument('--seed',type=int,help='For replay only. Keep hidden until scoring.')
    args = parser.parse_args()
    build(args.tracks,args.output,secrets.randbits(128) if args.seed is None else args.seed)
