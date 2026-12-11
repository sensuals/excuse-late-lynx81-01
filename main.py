"""Excuse for Being Late (Lynx81) entry program.

Writes one deterministic one-line excuse to /output/entry.txt.
Standard library only; no network. The entry text is a scaffold
placeholder and will be replaced by the locked candidate through
a direct edit in the recorded session.
"""

import os

# GEN-3 provisional champion: the flatmate's photo is the witness,
# one minute apart. Artifact-corpus duel decides the final lock.
ENTRY = "I texted 'five minutes away' at 8:04. My flatmate sent back a photo of me asleep at 8:05."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
