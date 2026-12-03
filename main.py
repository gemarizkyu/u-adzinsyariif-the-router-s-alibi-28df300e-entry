"""The Router's Alibi — make.fun entry (program/v1).

Writes one original one-liner to /output/entry.txt: the excuse a home
Wi-Fi router gives for dropping the connection at the worst possible
moment. Deterministic: the same fixed line, byte for byte, on every run.
No randomness, no network, no clock, no input files.

Outside the grader container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

LINE = "I saw your boss join the call and panicked — even routers get stage fright with forty-seven devices watching."

# Why this line: the worst moment is concrete (the boss joins the call),
# the excuse is human (stage fright), and the turn is the audience —
# forty-seven devices watching — so the router is not broken, it is a
# nervous performer who froze in front of a crowd.


def main():
    if len(LINE) < 1 or len(LINE) > 140 or not LINE.strip():
        raise SystemExit(f"entry line must be 1-140 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
