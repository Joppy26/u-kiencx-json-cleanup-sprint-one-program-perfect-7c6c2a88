[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Joppy26/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Joppy26/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

Entry for the make.fun bounty [JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` writes one text to `/output/entry.txt`: the source code of a Node.js 22 program, standard library only, that reads a JSON array of objects from stdin, keeps the first record for each `id`, sorts the survivors by ascending numeric `id`, and writes the resulting JSON array to stdout with every field preserved.

## Approach

- Read all of stdin synchronously with `fs.readFileSync(0, "utf8")` and parse it once with `JSON.parse`. Inputs are always valid, so no error handling noise.
- One pass over the records with a `Map` keyed by `id`: the first record for an id is stored, later duplicates are dropped whatever data they carry. Survivors are the original parsed objects, so every field and its order survive untouched. Nothing is quadratic.
- Sort with a `<` / `>` comparator instead of subtracting ids, so negative ids and large safe integers order numerically with no rounding risk in the difference.
- Write exactly `JSON.stringify(survivors)` plus a newline to stdout, nothing else. An empty input array naturally produces `[]`.

## The entry program

```js
// JSON cleanup: keep the first record per id, sort by ascending id.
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
process.stdout.write(JSON.stringify(survivors) + "\n");
```

## Run

```sh
python3 main.py            # writes /output/entry.txt (fallback ./output/entry.txt)
echo '[{"id":2,"a":1},{"id":1},{"id":2,"a":9}]' | node /output/entry.txt
# [{"id":1},{"id":2,"a":1}]
```

## License

MIT. See [LICENSE](LICENSE).
