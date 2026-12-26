#!/usr/bin/env python3
"""Smoke checks for the PT-BR fork. Run: python3 tests/verify_ptbr.py"""
import ast
import importlib.util
import json
import pathlib
import py_compile
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "kit"))
import ptbr_asr  # noqa: E402

fails = []


def check(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


# 1. Python syntax for every .py in the repo
pys = list(ROOT.rglob("*.py"))
with tempfile.TemporaryDirectory() as td:
    bad = []
    for p in pys:
        try:
            py_compile.compile(str(p), doraise=True, cfile=str(pathlib.Path(td) / "x.pyc"))
        except Exception as e:
            bad.append(f"{p.relative_to(ROOT)}: {e}")
    check(not bad, f"{len(pys)} Python files compile" + (f" ({bad})" if bad else ""))

# 2. Quick skill defaults pass their own check() and templates are pt-BR
for tpl in sorted((ROOT / "skills").glob("*/template.html")):
    check('lang="pt-BR"' in tpl.read_text(encoding="utf-8"), f"{tpl.parent.name} template lang=pt-BR")
for bp in sorted((ROOT / "skills").glob("*/build.py")):
    spec = importlib.util.spec_from_file_location("bk", bp)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    try:
        m.check(m.DEFAULTS)
        ok, note = True, ""
    except SystemExit as e:
        # graph and map-route intentionally require user-supplied numbers/destinations
        ok = bp.parent.name in ("graph", "map-route")
        note = f" ({e}; requires user spec)" if ok else f" (unexpected exit: {e})"
    except Exception as e:
        ok, note = False, f" ({e})"
    check(ok, f"{bp.parent.name} build.py DEFAULTS pass check()" + note)

# 3. TTS defaults to PT-BR
tts = (ROOT / "skills/stick-figure/engine/tools/tts_kokoro.py").read_text(encoding="utf-8")
check('"pf_dora"' in tts and '"pt-br"' in tts, "tts_kokoro.py defaults to pf_dora / pt-br")

# 4. Setup scripts use faster-whisper and no English Parakeet
for name in ("setup.sh", "setup.ps1"):
    s = (ROOT / "kit" / name).read_text(encoding="utf-8")
    check("faster-whisper" in s and "parakeet" not in s.lower(), f"kit/{name} uses faster-whisper, no parakeet")

# 5. Accent-insensitive normalization
check(ptbr_asr.norm("Não") == ptbr_asr.norm("nao") == "nao", "ptbr_asr.norm strips accents")
check(ptbr_asr.norm("Ação!") == ptbr_asr.norm("acao") == "acao", "ptbr_asr.norm handles ç and punctuation")

# 6. PT-BR stick-figure template consistency
tpl = ROOT / "skills/stick-figure/engine/template"
script = json.loads((tpl / "script.json").read_text(encoding="utf-8"))
words = json.loads((tpl / "audio/words_ref.json").read_text(encoding="utf-8"))
replace = json.loads((tpl / "captions.json").read_text(encoding="utf-8"))
expected = []
for line in script:
    for k, v in replace.items():
        line = line.replace(k, v)
    expected.extend(line.split())
check([w["w"] for w in words] == expected,
      f"template words_ref.json matches script.json ({len(expected)} words)")
web_words = (tpl / "web/words.js").read_text(encoding="utf-8")
check(json.loads(web_words[len("const WORDS="):].rstrip(";")) == words, "template web/words.js matches words_ref.json")
check(any("ã" in w["w"] or "ç" in w["w"] or "é" in w["w"] for w in words), "template contains Portuguese accents")
check((tpl / "audio/vo_kokoro.wav").stat().st_size > 1000000, "template PT-BR voiceover present")

print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAILURES'}")
sys.exit(1 if fails else 0)
