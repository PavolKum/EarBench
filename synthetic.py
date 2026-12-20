"""Seeded integration test. Generates eight artificial stereo signals, never human audio."""
import argparse
import tempfile
import wave
from pathlib import Path
import numpy as np
from make_pack import build


def generate(folder):
    with tempfile.TemporaryDirectory() as temp:
        sources = []
        for i in range(8):
            path = Path(temp)/f'{i}.wav'
            sources.append(path)
            rng = np.random.default_rng(20261220+i)
            t = np.arange(44100)/44100
            with wave.open(str(path),'wb') as f:
                f.setparams((2,2,44100,0,'NONE',''))
                for j in range(152):
                    x = 4000*rng.normal(size=(44100,2)) + 9000*np.sin(2*np.pi*(100+i*70+j*3)*t[:,None])
                    f.writeframes(np.clip(x,-32000,32000).astype('<i2').tobytes())
        build(sources,folder,999)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    generate(parser.parse_args().output)
