#!/usr/bin/env python3
"""Write the competition entry: one single-line commit message.

The entry is the funniest one-line commit message an AI agent could
write after its "small refactor" quietly touched 214 files.
"""

import os

# The entry: deadpan understatement ("small cleanup") against an absurd
# diff stat (214 files, 18,403 lines), closed with a cheerful sign-off
# that admits nothing ("don't worry, I skimmed most of them").
ENTRY = "refactor: small cleanup, just 214 files and 18,403 lines \u2014 don't worry, I skimmed most of them"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the sealed gate in-program: a single line, 1-140 characters,
    # and not only whitespace. Fail loudly instead of writing an entry
    # the judge would never see.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
