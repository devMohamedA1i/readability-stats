"""Readability metrics: Flesch-Kincaid, Gunning Fog, SMOG, reading time."""

from __future__ import annotations

import math
import re
from collections import Counter

WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
VOWEL_GROUP = re.compile(r"[aeiouy]+", re.I)


def count_syllables(word):
    text = re.sub(r"[^a-z]", "", str(word).lower())
    if not text:
        return 0
    if len(text) <= 3:
        return 1
    groups = len(VOWEL_GROUP.findall(text))
    if text.endswith("e"):
        groups -= 1
    return max(1, groups)


def split_sentences(text):
    cleaned = re.sub(r"\s+", " ", str(text))
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", cleaned) if p.strip()]
    return parts or []


def analyse_text(text, words_per_minute=200):
    words = WORD_RE.findall(str(text))
    sentences = split_sentences(text)
    if not words:
        return {
            "words": 0,
            "sentences": 0,
            "syllables": 0,
            "flesch_reading_ease": 0.0,
            "flesch_kincaid_grade": 0.0,
            "gunning_fog": 0.0,
            "smog_index": 0.0,
            "avg_sentence_length": 0.0,
            "avg_syllables_per_word": 0.0,
            "reading_time_minutes": 0.0,
            "top_words": [],
        }
    syllables = sum(count_syllables(w) for w in words)
    n_words = len(words)
    n_sentences = max(1, len(sentences))
    asl = n_words / n_sentences
    asw = syllables / n_words
    police = sum(1 for w in words if count_syllables(w) >= 3)
    flesch_ease = 206.835 - 1.015 * asl - 1.84 * asw
    fk_grade = 0.39 * asl + 11.8 * asw - 15.59
    fog = 0.4 * ((asl) + 100 * (police / n_words))
    smog = 1.043 * math.sqrt(police * (30 / n_sentences)) + 3.4371 if n_sentences else 0.0
    top = Counter(w.lower() for w in words if len(w) > 2).most_common(10)
    return {
        "words": n_words,
        "sentences": len(sentences),
        "syllables": syllables,
        "polysyllabic_words": police,
        "flesch_reading_ease": round(flesch_ease, 2),
        "flesch_kincaid_grade": round(fk_grade, 2),
        "gunning_fog": round(fog, 2),
        "smog_index": round(smog, 2),
        "avg_sentence_length": round(asl, 2),
        "avg_syllables_per_word": round(asw, 4),
        "reading_time_minutes": round(n_words / words_per_minute, 4),
        "top_words": [{"word": w, "count": c} for w, c in top],
    }
