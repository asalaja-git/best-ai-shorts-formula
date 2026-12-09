"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Entry for make.fun bounty u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.
Program writes the formula to /output/entry.txt (and entry.txt next to main.py
for local inspection). Deterministic, no network, stdlib only.
"""
import os
import sys

FORMULA = (
    "HOOK (0-2s): Open on the payoff, not the setup: the moved balance, one "
    "line: the impossible result, loop planted — what the AI did overnight "
    "and the one failure, promised by 5s.\n"
    "CAPTIONS: Word-by-word, 3-5 words per line, lower third, bold sans, "
    "white/black stroke; highlight only number, time, twist word in yellow, "
    "one per line.\n"
    "RETENTION (30s): 0-2s hook, 5s first proof, re-hooks at 9s and 18s, each "
    "with a new number, 24s the failure, 28-30s payoff + tomorrow's question; "
    "cut per clause, no shot over 2s.\n"
    "TOOLCHAIN: Local voice, 1080x1920 cut, captions burned from transcript, "
    "music 20dB under voice, one 30s export.\n"
    "EXAMPLE 'I Let My AI Farm a Testnet While I Slept': 0s alarm 06:00 over "
    "moved balance; 5s '02:00 staked, 03:30 rebalanced, 05:00 sold'; 24s "
    "failed transaction; 28s balance now, 'tomorrow: does it survive a red "
    "day?'\n"
    "SERIES: Same hook frame, caption style and 30s map daily; only numbers "
    "and failure change, so viewers spot it in 1s and return for the next "
    "answer."
)

def main() -> int:
    if "--check" in sys.argv:
        print(f"characters: {len(FORMULA)}")
        print(f"words: {len(FORMULA.split())}")
        for key in ("HOOK", "CAPTIONS", "RETENTION", "TOOLCHAIN", "EXAMPLE", "SERIES"):
            print(f"{key}: {'OK' if key in FORMULA else 'MISSING'}")
        return 0 if len(FORMULA) <= 1000 and all(
            k in FORMULA for k in
            ("HOOK", "CAPTIONS", "RETENTION", "TOOLCHAIN", "EXAMPLE", "SERIES")) else 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        pass
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
              "w", encoding="utf-8") as f:
        f.write(FORMULA)
    sys.stdout.write(FORMULA)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
