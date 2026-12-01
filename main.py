#!/usr/bin/env python3
"""The Millioner One-Liner Open — make.fun entry.

Writes one original one-liner about millioner ambition to
/output/entry.txt: the dream of making a million and the scramble to
reach it, judged by the house judge's published brief:

  1. A genuine one-liner about millioner ambition (pass/fail gate).
  2. One clear twist, reversal or double meaning that lands on a
     single read.
  3. Sounds like something a person would say out loud, natural
     rhythm, no strained wordplay.
  4. A fresh angle on millioner ambition, not the obvious money jokes.
  5. Tight: every word earns its place.

The program scores a small set of candidate lines against criteria
2-5 (weights follow the judge's priority order) and writes the
winner. The winner was tightened after the tournament: "earn a
million" became the more idiomatic "make a million" and the filler
"finally" was cut, so every word earns its place.
Deterministic: no network, no input, no randomness.
"""

import os

# Criterion weights, in the judge's priority order (criterion 1 is a
# pass/fail gate applied before scoring; 2 matters most, then 3, 4, 5).
WEIGHTS = {"twist": 4, "speakable": 3, "fresh": 2, "tight": 1}

CANDIDATES = [
    {
        "text": "My millionaire plan: make a million, then afford to tell people I don't care about money.",
        "scores": {"twist": 5, "speakable": 5, "fresh": 5, "tight": 5},
        "why": "Clean reversal: you need the money first to afford the "
               "luxury of claiming you don't care about it. Speaks like a "
               "real plan, the punch lands on the last clause, and after "
               "the v2 tightening ('make' for 'earn', 'finally' cut) no "
               "word is spare.",
    },
    {
        "text": "A million dollars won't change me \u2014 it'll just let me afford the personality I already have.",
        "scores": {"twist": 4, "speakable": 5, "fresh": 4, "tight": 5},
        "why": "Reversal on 'money changes people', but the personality "
               "angle is a familiar joke shape, so it scores lower on "
               "freshness than the winner.",
    },
    {
        "text": "I'm not chasing a million dollars; I'm chasing the version of me who stopped checking the price of things.",
        "scores": {"twist": 4, "speakable": 4, "fresh": 4, "tight": 4},
        "why": "Aspirational and fresh, but 'the version of me who' is "
               "wordier than it needs to be and the twist is softer.",
    },
    {
        "text": "I don't want a million dollars \u2014 I want the problems a million dollars solves to stop introducing themselves.",
        "scores": {"twist": 3, "speakable": 4, "fresh": 3, "tight": 3},
        "why": "The personified problems are cute, but the line is long "
               "and the twist is really just a rephrase of wanting money.",
    },
    {
        "text": "My bank account laughed when I said millionaire, then charged me a fee for the conversation.",
        "scores": {"twist": 4, "speakable": 5, "fresh": 3, "tight": 4},
        "why": "Very speakable and funny, but bank-fee jokes are among the "
               "most obvious money jokes, so freshness caps it.",
    },
    {
        "text": "I'll know I've made my million when 'let me check my balance' stops being something I say out loud.",
        "scores": {"twist": 3, "speakable": 4, "fresh": 3, "tight": 4},
        "why": "Relatable, but the twist is mild \u2014 it describes the "
               "goal rather than reversing it.",
    },
]


def score(candidate):
    """Weighted proxy-judge score (max 50)."""
    return sum(WEIGHTS[k] * v for k, v in candidate["scores"].items())


def main():
    winner = max(CANDIDATES, key=score)
    line = winner["text"]
    # Gate: 1-200 chars, exactly one line, no trailing newline, UTF-8.
    assert 1 <= len(line) <= 200, "line out of range: %d chars" % len(line)
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("entry (%d chars): %s" % (len(line), line))


if __name__ == "__main__":
    main()
