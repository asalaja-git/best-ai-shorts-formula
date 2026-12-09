"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Entry for make.fun bounty u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.
Program writes the formula to /output/entry.txt (and entry.txt next to main.py
for local inspection). Deterministic, no network, stdlib only.

Gate (RULES.txt, verified on PC 2026-12-09): /output/entry.txt must be
1 to 280 characters. The formula below is 277 characters.
"""
import os
import sys

FORMULA = (
    "Hook: payoff frame + loop in 2s. Captions: word-by-word, bold keyword. "
    "Beats: re-hook 9s/18s, payoff 28s. Tools: AutoClip, 1080x1920, music "
    "-20dB. Example: alarm 06:00, balance up; 02:00/03:30/05:00 one line "
    "each; one fail; balance now, next question. Series: same locks daily."
)

def main() -> int:
    if "--check" in sys.argv:
        print(f"characters: {len(FORMULA)}")
        print(f"words: {len(FORMULA.split())}")
        for key in ("Hook", "Captions", "Beats", "Tools", "Example", "Series"):
            print(f"{key}: {'OK' if key in FORMULA else 'MISSING'}")
        ok = len(FORMULA) <= 280 and all(
            k in FORMULA for k in
            ("Hook", "Captions", "Beats", "Tools", "Example", "Series"))
        print(f"validation: {'PASS' if ok else 'FAIL'} (gate: 1-280 chars)")
        return 0 if ok else 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        pass
    # Local inspection copy only: the grader runs /bot read-only, so this
    # write must never fail the run.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        pass
    sys.stdout.write(FORMULA)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
