"""JSON Cleanup Sprint: one program, perfect output.

The entry text is a Node.js 22 program (standard library
only) that reads a JSON array of records from stdin, keeps
the first record for each id, sorts the survivors by
ascending numeric id, and writes the resulting JSON array
to stdout with every field preserved.
"""

import os

PROGRAM = '''const { readFileSync } = require("node:fs");

// The whole input is one JSON array of records.
const input = readFileSync(0, "utf8");
const records = input.trim() === "" ? [] : JSON.parse(input);

// One pass, first record wins: index each record by id
// only if that id is new, so later duplicates carrying
// different data are dropped and every field of the
// surviving record is preserved exactly as given.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by id as a number, so negatives and large safe
// integers order numerically, never as strings. The
// > / < comparison stays exact at the safe-integer
// extremes, where subtraction could round.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id > b.id ? 1 : a.id < b.id ? -1 : 0
);

// Exactly the resulting JSON array, nothing else.
process.stdout.write(JSON.stringify(cleaned) + "\\n");
'''


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
