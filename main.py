"""Write the JSON cleanup program (Node.js 22 source) to /output/entry.txt."""

import os

PROGRAM = """// Keep the first record per id, sort by ascending numeric id.
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { chunks.push(chunk); });
process.stdin.on("end", () => {
  const records = JSON.parse(chunks.join(""));
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record); // later duplicates are dropped
    }
  }
  // Compare with > and < so large safe-integer ids order exactly.
  const sorted = [...firstById.values()].sort(
    (a, b) => (a.id > b.id) - (a.id < b.id)
  );
  process.stdout.write(JSON.stringify(sorted));
});
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PROGRAM)
