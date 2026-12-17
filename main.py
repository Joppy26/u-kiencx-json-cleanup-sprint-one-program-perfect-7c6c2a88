# SPDX-License-Identifier: MIT
"""JSON Cleanup Sprint entry for make.fun.

Writes one text to /output/entry.txt: the source code of a Node.js 22
program (standard library only) that reads a JSON array of objects from
stdin, keeps the first record for each id, sorts the survivors by
ascending numeric id, and writes the resulting JSON array to stdout
with every field preserved.

Deterministic: no randomness, no wall clock, no network. Two runs write
identical bytes. If /output is not writable, falls back to
./output/entry.txt. MAKEFUN_OUTPUT_DIR overrides the output directory.
"""
import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by ascending id.
// Node.js 22, standard library only.
const fs = require("node:fs");

// Read stdin fully and parse the JSON array of records.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index the first record per id. Later duplicates are
// dropped whatever data they carry; survivors keep every field.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort numerically so negatives and large safe integers order
// correctly; < / > avoids rounding from subtracting large ids.
const survivors = [...firstById.values()]
  .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

// Output exactly the resulting JSON array ([] for empty input).
process.stdout.write(JSON.stringify(survivors) + "\\n");
"""


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(outdir, exist_ok=True)
        path = os.path.join(outdir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        outdir = os.path.join(".", "output")
        os.makedirs(outdir, exist_ok=True)
        path = os.path.join(outdir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
