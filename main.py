#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt with no trailing newline."""

import os

LINE = 'Lovely blue tenants, terrible neighbours: they light my nights, borrow my gravity for their seas, and blame me for the tides.'


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
