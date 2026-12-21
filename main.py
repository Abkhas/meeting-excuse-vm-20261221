# SPDX-License-Identifier: MIT
import os

LINE = (
    "Sorry, I remembered at 2:47, hoped nobody noticed for thirteen "
    "minutes, and by then joining felt like confessing."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
