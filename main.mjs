import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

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
