# JSON Cleanup Sprint: One Program, Perfect Output

Reference-quality Node.js 22 stdlib-only program that deduplicates JSON arrays by `id` (first-wins), sorts numerically (overflow-safe), and preserves all fields.

## Entry Program (JavaScript)

```js
const fs = require('fs');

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

console.log(JSON.stringify(sortedRecords));
```

## Badges

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/katsumitasachiko-afk/json-cleanup-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/katsumitasachiko-afk/json-cleanup-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

## License

MIT License

Copyright (c) 2026 katsumitasachiko-afk

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.