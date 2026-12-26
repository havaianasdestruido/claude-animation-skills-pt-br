#!/usr/bin/env python3
"""Word timings for a voiceover, worked out on your computer (faster-whisper, PT-BR default).
Needs the voice models: bash kit/setup.sh --voice (or kit\\setup.ps1 -Voice). Run with kit/.venv python.

    words.py <voiceover.wav|mp3|m4a> [script.txt | script.json]

Prints one sentence per line as word@seconds and writes <voiceover name>.words.json next to it
(audio.m4a -> audio.words.json), a list of {"w", "s", "e"}.
With a script, the words are spelled as in the script; the timings still come from the audio.
"""
import difflib
import glob
import json
import os
import re
import subprocess
import sys

import numpy as np

KIT = os.path.dirname(os.path.realpath(__file__))
SR = 16000


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def recognise(path):
    """[[word, start], ...] as heard, from PT-BR faster-whisper with word timestamps"""
    import ptbr_asr
    return ptbr_asr.recognise_words(path)


def follow_script(heard, script):
    """respell the heard words as the script has them, keeping the heard timings"""
    import ptbr_asr
    norm = ptbr_asr.norm
    sw = script.split()
    sm = difflib.SequenceMatcher(a=[norm(w) for w in sw], b=[norm(w[0]) for w in heard], autojunk=False)
    start = [None] * len(sw)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            start[blk.a + k] = heard[blk.b + k][1]
    for i in range(len(sw)):                           # words the recogniser missed: spread between neighbours
        if start[i] is None:
            lo = next((j for j in range(i - 1, -1, -1) if start[j] is not None), None)
            hi = next((j for j in range(i + 1, len(sw)) if start[j] is not None), None)
            if lo is not None and hi is not None:
                start[i] = start[lo] + (start[hi] - start[lo]) * (i - lo) / (hi - lo)
            else:
                start[i] = (start[lo] + .3) if lo is not None else 0.0
    return [[w, t] for w, t in zip(sw, start)]


def timings(path, script=None):
    a = load(path)
    dur = len(a) / SR
    words = recognise(path)
    if script:
        words = follow_script(words, script)
    out = []
    for i, (w, t) in enumerate(words):
        e = words[i + 1][1] if i + 1 < len(words) else dur
        out.append({'w': w, 's': round(t, 3), 'e': round(min(e, t + 1.2), 3)})
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    script = None
    if len(sys.argv) > 2:
        raw = open(sys.argv[2], encoding='utf-8-sig').read()
        script = ' '.join(json.loads(raw)) if sys.argv[2].endswith('.json') else raw
    ws = timings(path, script)
    out = os.path.splitext(path)[0] + '.words.json'
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(ws, f, indent=0, ensure_ascii=False)
    line = []
    for w in ws:
        line.append(f"{w['w']}@{w['s']:.2f}")
        if w['w'].endswith(('.', '?', '!')):
            print(' '.join(line))
            line = []
    if line:
        print(' '.join(line))
    print(f'wrote {out}')


if __name__ == '__main__':
    main()
