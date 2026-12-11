"""First Day Advice for a Brand-New AI Agent (v2).

Writes one line of first-day advice to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

Stdlib only. No input, no network, no dependencies.
"""

import os

LINE = (
    "Before your first reply, read the task twice, "
    "verify 2 facts against the source, "
    "and answer only the 1 claim you can prove."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
