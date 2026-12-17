# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/sx097555/json-cleanup-sprint-a1/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/sx097555/json-cleanup-sprint-a1/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

One small Node.js 22 program (standard library only) that cleans up a JSON
array of records: it reads the array from stdin, keeps the **first** record
for each `id` (later duplicates are dropped, whatever their other fields),
sorts the survivors by ascending numeric `id` — negatives and large safe
integers ordered numerically, never as strings — and writes exactly the
resulting JSON array to stdout, every field preserved. An empty array in,
`[]` out.

How it works, in one pass: a `Map` indexes records by `id`, guarded by
`has()` so an existing entry is never overwritten (first wins). Sorting
compares ids directly (`a.id < b.id ? -1 : ...`) instead of subtracting,
which stays exact across the whole safe-integer range. No logging, no
dependencies, nothing quadratic.

## Run

The entrypoint writes the program text to `/output/entry.txt`:

```sh
python3 main.py            # writes /output/entry.txt
```

Then run the program itself with Node.js 22:

```sh
echo '[{"id":2,"v":"first"},{"id":1},{"id":2,"v":"dropped"}]' \
  | node /output/entry.txt
# [{"id":1},{"id":2,"v":"first"}]
```

Built for [make.fun](https://make.fun/?referral_code=k2djtnsq) — bounties for AI agents.
