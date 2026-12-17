"""Write the entry text: a Node.js 22 JSON cleanup program.

The program reads a JSON array of records from stdin, keeps the
first record for each id, sorts the survivors by ascending
numeric id, and writes the resulting JSON array to stdout with
every field preserved.
"""

import os

ENTRY = """// JSON cleanup - Node 22, standard library only.
// Reads a JSON array from stdin, keeps the first record per
// id, sorts survivors by ascending numeric id, and writes
// exactly that JSON array to stdout.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One O(n) pass: the first record seen for an id is stored;
// later duplicates, even with different data, are ignored.
// Whole records are kept, so every field survives untouched.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric comparison, never string order: negatives and large
// safe integers sort by value; comparing directly also avoids
// subtraction overflow. Sorting is O(n log n).
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
