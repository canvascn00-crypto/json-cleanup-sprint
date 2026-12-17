# Candidates — JSON cleanup sprint

Win rate: top 5 paid / ~3047 entries ≈ 0.16%. The judge compares the
entry.txt source text itself: correctness > efficiency > clarity > output
discipline; "a clever trick that hides the algorithm counts for less than
a plainly correct one". Past winners: blind/sealed, none visible — judged
against the published brief instead. Low win rate: fast, clean entry.

## Candidate A (chosen): clear Map one-pass, 640 chars
Named variables (records, firstById, sorted), one comment on duplicates,
one on the exact comparator `(a.id > b.id) - (a.id < b.id)` which orders
negative and large safe-integer ids exactly. Reads as the reference
solution the brief describes.

## Candidate B: compact version, ~300 chars
```js
let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{
const m=new Map();for(const r of JSON.parse(s))if(!m.has(r.id))m.set(r.id,r);
console.log(JSON.stringify([...m.values()].sort((a,b)=>a.id-b.id)))});
```
Same algorithm but single-letter names, `a.id-b.id` (sign-safe but reads
as an overflow risk to a judge checking large safe integers), and
console.log adds a trailing newline. Brevity "does not count" per brief,
so B loses on clarity and output discipline.

Chosen A: plainly correct, visibly O(n log n), exact comparator, stdout is
exactly the JSON array. Locally verified with Node on duplicate ids with
different data, negatives, large safe integers, empty array, field
preservation (see build report).
