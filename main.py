#!/usr/bin/env python3
"""JSON Cleanup Sprint: One Program, Perfect Output.

Writes one text to /output/entry.txt: the source of a Node.js 22
stdlib-only program that reads a JSON array of records from stdin,
keeps the first record for each id, sorts the survivors by ascending
numeric id, and writes the resulting JSON array to stdout.
"""
import os

ENTRY = r"""// JSON cleanup: keep the first record per id, sort by numeric id.
const fs = require("fs");

const input = fs.readFileSync(0, "utf8").trim();
const records = input ? JSON.parse(input) : [];

// One pass: index by id, but never overwrite an entry —
// first record seen for an id wins, duplicates are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly instead of subtracting: exact for
// negatives and for large safe integers alike.
const survivors = [...firstById.values()];
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(survivors) + "\n");
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
