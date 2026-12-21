"""AI stocks versus Bitcoin, settled in one line.

The argument is the old gold-rush one: selling shovels beats
hoping the particular mine you picked happens to contain gold.
"""

import os

PICK = (
    "AI stocks win the next year: they sell the shovels, collect the cash flow, "
    "and get paid whether the gold rush is real or not. Bitcoin just hopes."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "entry.txt")
    with open(out_file, "w", encoding="utf-8") as fh:
        fh.write(PICK + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
