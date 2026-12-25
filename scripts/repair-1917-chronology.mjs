import fs from 'node:fs/promises';
import assert from 'node:assert/strict';

// Preserve the locked archival HTML. Apply only this reviewed correction to
// the generated article, before the public search index is built.
const ARTICLE = 'public/2023/10/21/cultural-significance-no-7-2/index.html';
const oldDate = 'This was completed on February 18, 197. A few months after the reconstruction, on April 23, construction of a separate building for the Quarters of the Superintendent of the Government Orphanage was started, and was completed on June 4,1917.</p>';
const newDate = 'This work was completed on February 18, 1917. Construction of separate quarters for the superintendent of the Government Orphanage began on April 23 and was completed on June 4, 1917.</p><p><strong>Editorial correction (December 25, 2026):</strong> The 1917 Philippine Health Service report (pp. 153–154) confirms these dates. The original article contained a mistyped year and an incorrect fiscal-year citation. The report documents the two construction projects but does not establish their exact rank among model sanitary houses or the identity of the surviving Olympia walls.</p>';
const oldCitation = 'Report of the Office of Sanitary Engineering by Edward L. Barber, Sanitary Engineer, Report of the Philippine Health Service for the Fiscal Year from January 1 to December 31, 1916 (Manila: Bureau of Printing, 1917), <a href="https://archive.org/details/acw9791.1917.001.umich.edu/page/152/mode/2up?q=Orphanage" rel="noreferrer noopener" target="_blank">https://archive.org/.../acw9791.1917.../page/152/mode/2up...</a>';
const newCitation = 'Edward L. Barber, “Report of the Office of Sanitary Engineering,” <em>Report of the Philippine Health Service for the Fiscal Year from January 1 to December 31, 1917</em> (Manila: Bureau of Printing, 1918), pp. 153–154. <a href="https://archive.org/details/acw9791.1917.001.umich.edu/page/154/mode/1up" rel="noreferrer noopener" target="_blank">Read the original report</a>';

function occurrences(text, needle) { return text.split(needle).length - 1; }

function repair(html) {
  if (!html.includes('<meta name="robots" content="noindex,nofollow">')) throw Error('Missing noindex safeguard');
  const pairs = [[oldDate, newDate], [oldCitation, newCitation]];
  const states = pairs.map(([old, current]) => {
    const a = occurrences(html, old), b = occurrences(html, current);
    if (a === 1 && b === 0) return 'old';
    if (a === 0 && b === 1) return 'current';
    throw Error('Missing, duplicated or unrecognized correction target');
  });
  if (states[0] !== states[1]) throw Error('Partial historical correction');
  if (states[0] === 'current') return html;
  return pairs.reduce((s, [old, current]) => s.replace(old, current), html);
}

if (process.argv.includes('--self-test')) {
  const source = '<meta name="robots" content="noindex,nofollow">' + oldDate + oldCitation;
  const result = repair(source);
  assert.equal(result, source.replace(oldDate, newDate).replace(oldCitation, newCitation));
  assert.equal(repair(result), result);
  assert.throws(() => repair(source.replace(oldDate, 'changed')));
  assert.throws(() => repair(source + oldCitation));
  assert.throws(() => repair(source.replace(oldDate, newDate)), /Partial/);
  assert.throws(() => repair(source.replace('noindex,nofollow', 'index,follow')));
  console.log('1917 chronology correction: six regression assertions PASS.');
} else {
  const html = await fs.readFile(ARTICLE, 'utf8');
  const corrected = repair(html);
  if (corrected !== html) await fs.writeFile(ARTICLE, corrected);
  console.log('1917 chronology and primary-source citation verified.');
}
