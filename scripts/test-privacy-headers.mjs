import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';

// Pages cannot set a project-specific X-Robots-Tag on binary responses.
// Check published HTML without claiming media or host-level crawler protection.
function check(html, file) {
  const tags = [...html.matchAll(/<meta\s+name="robots"\s+content="([^"]+)"/gi)];
  assert.equal(tags.length, 1, 'Expected one robots meta: ' + file);
  assert.equal(tags[0][1], 'noindex,nofollow', 'Preview robots policy changed: ' + file);
}
for (const bad of ['', '<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex,nofollow"><meta name="robots" content="index,follow">'])
  assert.throws(() => check(bad, 'fixture'));
const robots = await fs.readFile('public/robots.txt', 'utf8');
assert.match(robots, /^User-agent:\s*\*\s*\nDisallow:\s*\/\s*$/m);
let count = 0;
for (const file of await fs.readdir('public', {recursive: true})) {
  if (!file.endsWith('.html')) continue;
  check(await fs.readFile(path.join('public',file),'utf8'),file);
  count++;
}
assert.equal(count,17,'Expected homepage, 15 published documents and 404');
console.log('HTML preview indexing directives PASS; project-path robots and missing custom media HTTP headers remain a hosting limitation.');
