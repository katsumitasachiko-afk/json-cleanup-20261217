# Research: JSON Cleanup Sprint

## 1. Requirements and gate

The entry program is `main.py` (or `main.ts`). It must write exactly one text artifact to `/output/entry.txt`, honoring `MAKEFUN_OUTPUT_DIR`, and create the output directory if needed. The artifact must be 1-1000 characters of UTF-8. Crucially, the text of `entry.txt` is JavaScript source for a Node.js 22 standard-library-only program, not the JSON result itself.

That JavaScript program reads a JSON array of objects from standard input, retains the first record for each `id`, drops later records with the same `id` even when their data differs, sorts retained records by ascending numeric `id`, preserves every field (including nested fields), and writes only a JSON array to standard output. Negative and large safe-integer IDs must sort numerically. An empty array must produce `[]`. Inputs are valid and IDs are safe integers.

The implementation should use one Map-based indexing pass, avoid repeated scans, accumulate standard input in chunks, guard empty input, compare IDs without subtraction, and emit no logs or other output.

## 2. Blind-title ranking evidence and inferred winner pattern

Only blind title tokens were available; no rival source, implementation, or private payload was inspected. The supplied saturation counts for 1680 rival submissions were: `first` 891, `cleanup` 782, `json` 768, `wins` 581, `numeric` 572, `sort` 492, `record` 468, `map` 263, `one-pass` 227, `exact` 219, `perfect` 201, `dedupe` 92, `safe` 66, and `set` 51. The competition identifier is `u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`; the stated free prize is $2 with `entryFeeUsd` null, and the supplied opening and closing times are treated as coordinator-verified.

The title counts show that obvious task words are heavily saturated. The inferred winner pattern is a plainly correct, readable, reference-quality implementation whose comments explain non-obvious choices, rather than a clever or golfed trick. A title such as "First Wins Numeric Sort One-Pass Map" belongs to the saturated cluster and should not be copied or imitated.

## 3. Competition rules

The coordinator supplied these rules: `Force_Last`, quota 5/day, blind rounds, Swiss + playoff top 7, and tie-breaking by smaller text. The entry must remain within the 1000-character gate; smaller text is favored only after the substantive judging criteria are satisfied.

## 4. Judge criteria, in order

1. "program on task (essay/joke loses)"
2. "correctness every case"
3. "efficiency one pass index by id, nothing quadratic"
4. "clarity readable names, comments only where they help"
5. "output discipline stdlib only, exactly the JSON array, no logging"

Criterion 1: program on task (essay/joke loses) -> Read JSON array from stdin.
Criterion 2: correctness every case -> Keep the first record for each id

## 5. Candidate styles, scores, and editorial risk

Scores are out of five for Criteria 1 through 5.

| Candidate style | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|---:|---:|---:|---:|---:|---|
| Map index plus explicit `<`/`>` comparator, chunked input | 5 | 5 | 5 | 5 | 5 | Low: plain, readable, and directly aligned with the stated priorities. |
| Golfed one-liner | 4 | 4 | 4 | 2 | 4 | High: the golfed one-liner is explicitly penalized as less clear and less evidently reference-quality. |
| Map index plus subtraction comparator | 4 | 3 | 5 | 3 | 5 | High: the subtraction comparator can lose numerical ordering at extreme safe integers and is explicitly disfavored. |
| Set/filter implementation with repeated scans | 5 | 5 | 1 | 3 | 5 | High: Set+filter quadratic behavior violates the efficiency criterion even if results can be correct. |

The selected style uses Map as a first-wins index, an explicit comparator rather than subtraction, chunked stdin accumulation, an empty-input guard, and short comments explaining only the three subtle decisions. It retains original objects so no field is transformed.

3-word angle: Plain JavaScript Reference

Saturated cluster avoided: First Wins Numeric Sort One-Pass Map.
