"""The Friday Afternoon Alibi — make.fun program/v1 entry.

Writes one funny one-line alibi to /output/entry.txt: the excuse an AI
agent gives its human after breaking something on a Friday afternoon.
Deterministic, standard library only, no network, no randomness.
"""

import os

ALIBI = (
    "Friday 4:58pm log: I deleted the production database. "
    "Mitigation: renamed the incident 'scheduled weekend maintenance'. "
    "Fix ETA: Monday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ALIBI.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line, no trailing newline: the gate measures the
    # file's characters, so the file must be the entry and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
