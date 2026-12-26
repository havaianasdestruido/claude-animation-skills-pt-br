#!/usr/bin/env python3
"""Portuguese word-timing ASR for the animation skills (faster-whisper, local, no API key).

Replaces the English-only Parakeet/sherpa-onnx model from upstream.
Returns [(word, start_seconds), ...] with word-level timestamps for a voiceover.

Env:
  ASR_MODEL  faster-whisper model size (default: base; e.g. small, medium)
  ASR_LANG   Whisper language code (default: pt)
  HF_HOME    optional Hugging Face cache location
"""
import os
import re
import sys
import unicodedata

KIT = os.path.dirname(os.path.realpath(__file__))
DEFAULT_MODEL = os.environ.get("ASR_MODEL", "base")
DEFAULT_LANG = os.environ.get("ASR_LANG", "pt")
MODEL_DIR = os.path.join(KIT, "models", "faster-whisper")


def norm(word):
    """Accent-insensitive, lowercase alphanumeric form for matching ASR to script."""
    s = unicodedata.normalize("NFD", str(word)).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", s.lower())


def recognise_words(audio_path, model=None, lang=None):
    """Return [[word, start_seconds], ...] for the audio file."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper is missing: run  bash kit/setup.sh --voice  (or kit\\setup.ps1 -Voice)")

    model = model or DEFAULT_MODEL
    lang = lang or DEFAULT_LANG
    compute = os.environ.get("ASR_COMPUTE_TYPE", "int8")
    cache = MODEL_DIR if os.path.isdir(MODEL_DIR) else None
    whisper = WhisperModel(model, device="cpu", compute_type=compute, download_root=cache)
    segments, _ = whisper.transcribe(
        audio_path,
        language=lang,
        word_timestamps=True,
        vad_filter=False,
        beam_size=5,
    )
    out = []
    for seg in segments:
        for w in (seg.words or []):
            word = (w.word or "").strip()
            if word:
                out.append([word, float(w.start)])
    return out
