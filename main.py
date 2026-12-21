# SPDX-License-Identifier: MIT
import os

LINE = (
    "Sorry, I joined the wrong meeting, stayed for the praise, "
    "and left before the action items found me."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
