"""Publish the Node dedupe program as this bounty's entry text.

The judged artifact is the JavaScript source itself, so it is
embedded below verbatim (matching main.mjs byte for byte) and
written to entry.txt when this script runs. A raw triple-quoted
string keeps the backslash escapes in the JS exactly as authored.
If main.mjs ever changes, this embedded copy must change with it,
otherwise the judged entry would drift from the runnable program.
"""

import os
from pathlib import Path

NODE_DEDUPE_SOURCE = r"""import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

// Dedupe every input file line by line, keeping first occurrences
// in their original order and comparing rows as whole lines.
mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const rawLines = readFileSync(`/input/${name}`, 'utf8').split('\n');
  if (rawLines.at(-1) === '') rawLines.pop(); // drop trailing-newline artifact
  const alreadySeen = new Set();
  const keptRows = [];
  for (const row of rawLines) {
    const sizeBefore = alreadySeen.size;
    alreadySeen.add(row); // single Set operation decides novelty
    if (alreadySeen.size !== sizeBefore) keptRows.push(row);
  }
  const outputName = `${name.slice(0, -3)}.out`;
  writeFileSync(`/output/${outputName}`, keptRows.length ? keptRows.join('\n') + '\n' : '');
}
"""


def publish_node_source() -> Path:
    """Store NODE_DEDUPE_SOURCE as entry.txt in the output folder."""
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(NODE_DEDUPE_SOURCE) <= 1000
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(NODE_DEDUPE_SOURCE, encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    publish_node_source()
