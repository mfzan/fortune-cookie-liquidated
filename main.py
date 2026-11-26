"""Fortune cookie for the liquidated trader.

Writes one fortune-cookie message (at most 20 words) to /output/entry.txt.
The fortune sounds like a real second-person prophecy, then lands the joke:
it predicts the trader's NEXT liquidation too.
"""

import os

os.umask(0o022)

FORTUNE = (
    "You will rise from this liquidation wiser and wealthier, "
    "and this cookie guarantees you will be liquidated again by Tuesday."
)

MAX_WORDS = 20


def main() -> int:
    words = FORTUNE.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"fortune is {len(words)} words, over the {MAX_WORDS}-word limit"
        )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORTUNE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(words)}-word fortune to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
