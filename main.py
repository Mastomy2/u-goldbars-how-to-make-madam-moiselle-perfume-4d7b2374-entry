#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes one short DIY recipe (<=280 chars) to /output/entry.txt: an
original 'inspired by' recreation of the Madam Moiselle scent from its
public notes, with proportions, maceration steps and safety notes.
"""

import os

ENTRY = (
    "Madam Moiselle: 20% top\u2014orange, mandarin, bergamot, orange blossom; "
    "35% heart\u2014Turkish rose, jasmine, ylang ylang, mimosa; "
    "45% base\u2014patchouli, white musk, vanilla, vetiver, tonka, opoponax"
    "\u2014in perfumer's alcohol. Macerate 3 weeks, filter, rest 2 days. "
    "Patch-test; never ingest."
)


def main() -> None:
    # The sealed gate accepts 1-280 characters of UTF-8 text only.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
