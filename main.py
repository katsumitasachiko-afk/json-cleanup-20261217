#!/usr/bin/env python3
import os
import sys

JS_ENTRY = """const fs = require('fs');

// Read JSON array from stdin.
const stdin = fs.readFileSync(0, 'utf8');
if (!stdin.trim()) {
  // An empty input yields an empty array.
  console.log('[]');
  process.exit(0);
}

const records = JSON.parse(stdin);
const firstById = new Map();

// Keep the first record for each id with a first-wins Map guard.
// Later duplicates are dropped even when their data differs.
for (const record of records) {
  if (!firstById.has(record.id)) {
    // Preserve every field on the original record untouched.
    firstById.set(record.id, record);
  }
}

// Use an overflow-safe comparator, not subtraction.
const sortedRecords = [...firstById.values()].sort((left, right) => {
  if (left.id < right.id) return -1;
  if (left.id > right.id) return 1;
  return 0;
});

console.log(JSON.stringify(sortedRecords));"""

def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(JS_ENTRY)
    print(f"Wrote {len(JS_ENTRY)} chars to {output_path}")

if __name__ == '__main__':
    main()