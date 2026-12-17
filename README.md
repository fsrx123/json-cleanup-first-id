# json-cleanup-first-id

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/fsrx123/json-cleanup-first-id/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/fsrx123/json-cleanup-first-id/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun "JSON Cleanup Sprint: One Program, Perfect
Output" bounty. `main.py` writes one text to `/output/entry.txt`:
the source code of a Node.js 22 standard-library program that reads
a JSON array of records from stdin, keeps the first record for each
`id` (later duplicates, even with different data, are dropped),
sorts the survivors by ascending numeric `id` — negatives and large
safe integers ordered by value, never as strings — and writes the
resulting JSON array to stdout with every field preserved.

The Node program indexes records in a `Map` in a single O(n) pass,
then sorts in O(n log n), comparing ids directly so there is no
subtraction-overflow edge case. An empty array returns `[]`.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

To try the Node program itself, save the entry text as `clean.js`
and pipe a JSON array through it:

```sh
echo '[{"id":2,"name":"b"},{"id":-5,"name":"a"},{"id":2,"name":"dupe"}]' | node clean.js
# [{"id":-5,"name":"a"},{"id":2,"name":"b"}]
```
