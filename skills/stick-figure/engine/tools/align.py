# Align one continuous VO take (audio/vo_new.wav) to the script, word by word.
# Writes audio/words_new.json and audio/warp.json (old-time -> new-time anchors).
import json, re, difflib, os, shutil, numpy as np, soundfile as sf, sys
ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
KIT = os.path.realpath(os.path.join(ROOT, "..", "..", "..", "kit"))  # the voice models live in kit/models
sys.path.insert(0, KIT)
import ptbr_asr
src = sys.argv[1] if len(sys.argv) > 1 else 'audio/vo.wav'
a, sr = sf.read(src, dtype='float32')
if a.ndim > 1: a = a.mean(1)
dur = len(a) / sr
asr = ptbr_asr.recognise_words(src)
norm = ptbr_asr.norm
lines = json.load(open('script.json', encoding='utf-8-sig'))
REPL = json.load(open('captions.json', encoding='utf-8-sig')) if os.path.exists('captions.json') else {}
script = []
for li, L in enumerate(lines):
    for k, v in REPL.items(): L = L.replace(k, v)
    for w in L.split(): script.append((w, li))
# Match the recognized words to the script (accent-insensitive)
A = [norm(w[0]) for w in asr]; S = [norm(w) for w, _ in script]
sm = difflib.SequenceMatcher(a=S, b=A, autojunk=False)
start = [None] * len(script)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): start[blk.a + k] = asr[blk.b + k][1]
# interpolate words the recognizer missed
for i, (w, _) in enumerate(script):
    if start[i] is None:
        # interpolate between neighbours
        lo = next((j for j in range(i - 1, -1, -1) if start[j] is not None), None)
        hi = next((j for j in range(i + 1, len(script)) if start[j] is not None), None)
        if lo is not None and hi is not None: start[i] = start[lo] + (start[hi] - start[lo]) * (i - lo) / (hi - lo)
        elif lo is not None: start[i] = start[lo] + .3
        else: start[i] = 0
words = []
for i, (w, li) in enumerate(script):
    e = start[i + 1] if i + 1 < len(script) else dur
    words.append({'w': w, 's': round(start[i], 3), 'e': round(min(e, start[i] + 1.2), 3), 'line': li})
json.dump(words, open('audio/words_new.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
if not os.path.exists('audio/words_ref.json'): shutil.copy('audio/words_new.json', 'audio/words_ref.json')  # new reel: this voice becomes the timing reference
old = json.load(open('audio/words_ref.json', encoding='utf-8'))
assert len(old) == len(words), f'script changed since the animation was timed ({len(old)} vs {len(words)} words): re-time shots.js or delete audio/words_ref.json'
anchors = [[o['s'], n['s']] for o, n in zip(old, words)]
# keep strictly increasing
clean = [anchors[0]]
for p in anchors[1:]:
    if p[0] > clean[-1][0] + 1e-3 and p[1] > clean[-1][1] + 1e-3: clean.append(p)
json.dump({'anchors': clean, 'old_end': old[-1]['e'], 'new_end': dur}, open('audio/warp.json', 'w', encoding='utf-8'))
print('matched', sum(1 for b in sm.get_matching_blocks() for _ in range(b.size)), 'of', len(script), 'dur', round(dur, 2))
print(' '.join(f"{w['w']}@{w['s']:.2f}" for w in words[:20]))

open('web/words.js', 'w', encoding='utf-8').write('const WORDS=' + json.dumps(words, ensure_ascii=False) + ';')
open('web/warp.js', 'w', encoding='utf-8').write('window.WARP=' + json.dumps(json.load(open('audio/warp.json', encoding='utf-8'))) + ';')
