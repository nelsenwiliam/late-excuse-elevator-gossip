"""One-line late excuse, chosen from candidates scored on the judge brief.

Criteria, most important first: a real single-sentence excuse with a twist,
a fresh image (no traffic / dog-ate-homework cliches), tight wording, a line
a person could say out loud, and good-natured humour.
"""

import os
from pathlib import Path

# (line, excuse+twist, freshness, tightness, sayable, good-natured)
CANDIDATES = [
    ("Sorry I'm late - my alarm clock hit snooze on me, and frankly, I respect the confidence.", 4, 3, 4, 5, 5),
    ("Sorry I'm late; I got stuck behind a man walking his goldfish, and rushing him felt like a crime against patience.", 5, 5, 3, 3, 5),
    ("Sorry I'm late; my cat was hatching my keys, and disturbing a mother at work felt legally risky.", 5, 4, 5, 5, 5),
    ("Sorry I'm late, my GPS said recalculating so many times I started taking it personally.", 4, 3, 4, 5, 5),
    ("Sorry I'm late - I left on time, but my house keys staged a brief, successful hide-and-seek championship.", 4, 4, 3, 4, 5),
    ("Sorry I'm late; a pigeon looked at me like it knew my secrets, so I took the long way around its judgment.", 4, 5, 3, 4, 5),
    ("Sorry I'm late - my phone updated overnight and now my alarm has trust issues.", 4, 3, 5, 5, 5),
    ("Sorry I'm late, I was early until I realized I had dressed for yesterday and had to renegotiate with my wardrobe.", 4, 4, 3, 4, 5),
    ("Sorry I'm late — the elevator stopped at every floor to collect gossip, and I got trapped in the season finale.", 5, 5, 5, 5, 5),
    ("Sorry I'm late; my umbrella opened indoors and I had to wait out the bad luck like a responsible adult.", 4, 4, 4, 4, 5),
]

WEIGHTS = (5, 4, 3, 2, 1)


def pick():
    scored = []
    for line, *scores in CANDIDATES:
        assert 1 <= len(line) <= 160, line
        assert line.count(".") == 1 and line.endswith("."), line
        total = sum(s * w for s, w in zip(scores, WEIGHTS))
        scored.append((total, -len(line), line))
    return max(scored)[2]


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path("out")


def main():
    line = pick()
    target = output_dir() / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("out")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
