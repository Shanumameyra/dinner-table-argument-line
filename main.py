#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. Deterministic, no network, no randomness:
the line is fixed, so every run produces the same byte-identical text.
"""

import os
import sys

LINE = "If the turkey needs gravy to be edible, the turkey has already lost, and the gravy is just its lawyer."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    # The gate allows 1..180 characters; keep the line well inside it.
    assert 1 <= len(LINE) <= 180, "line out of gate range"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\n" not in LINE, "single line only"

    out_dir = os.path.dirname(OUTPUT_PATH)
    try:
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        # Write to a temp file in the same directory, then atomically
        # replace, so a read-only working directory never matters:
        # this program only ever touches the output directory.
        tmp_path = OUTPUT_PATH + ".tmp"
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        os.replace(tmp_path, OUTPUT_PATH)
    except OSError as exc:
        print(f"cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
