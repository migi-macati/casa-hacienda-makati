import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';

const site = new URL(process.argv[2]);
const base = site.pathname.replace(/\/$/, '');
const siteUrl = site.origin + base;
const dir = 'public';
const oldOrigin = 'https://casa-hacienda-makati.vercel.app';

for (const entry of await fs.readdir(dir, { recursive: true })) {
  if (!/\.(html|xml|txt)$/.test(entry)) continue;
  const file = path.join(dir, entry);
  const original = await fs.readFile(file, 'utf8');
  const result = original
    .replace(/(\b(?:href|src|data)=["'])\/(?!\/)/gi, '$1' + base + '/')
    .replaceAll('fetch("/search-index.json")', 'fetch("' + base + '/search-index.json")')
    .replaceAll(oldOrigin, siteUrl);
  await fs.writeFile(file, result);
}

const indexFile = path.join(dir, 'search-index.json');
const rows = JSON.parse(await fs.readFile(indexFile, 'utf8'));
for (const row of rows) row.url = base + row.url;
const index = JSON.stringify(rows);
await fs.writeFile(indexFile, index);
const provenanceFile = path.join(dir, 'search-provenance.json');
const provenance = JSON.parse(await fs.readFile(provenanceFile, 'utf8'));
provenance.routes = provenance.routes.map(route => base + route);
provenance.indexSha256 = createHash('sha256').update(index).digest('hex');
await fs.writeFile(provenanceFile, JSON.stringify(provenance, null, 2));
const mediaFile = path.join(dir, 'media-integrity.json');
const media = JSON.parse(await fs.readFile(mediaFile, 'utf8'));
for (const asset of media.assets) asset.path = base + asset.path;
await fs.writeFile(mediaFile, JSON.stringify(media, null, 2));

// Resolve neighbors by published title. No. 8 retains its original WordPress slug.
const series = rows.flatMap(row => {
  const match = /^Cultural Significance No\. (\d+)$/.exec(row.title);
  return match ? [{ ...row, number: Number(match[1]) }] : [];
}).sort((a, b) => a.number - b.number);
if (series.length !== 12 || series.some((item, i) => item.number !== i + 1)) {
  throw new Error('Expected the twelve numbered Cultural Significance articles');
}

const routes = ['/', ...rows.map(row => row.url.slice(base.length))];
if (routes.length !== 16 || new Set(routes).size !== routes.length) {
  throw new Error('Expected the homepage and fifteen published routes');
}
for (const route of routes) {
  if (!/^\/(?:[a-z0-9-]+\/)*$/.test(route)) throw new Error('Invalid route: ' + route);
  await fs.access(path.join(dir, route, 'index.html'));
}
for (const [i, item] of series.entries()) {
  const file = path.join(dir, item.url.slice(base.length), 'index.html');
  const html = await fs.readFile(file, 'utf8');
  if (html.split('</article>').length !== 2) throw new Error('Expected one article in ' + file);
  const links = [];
  if (i > 0) links.push(`<a rel="prev" href="${series[i - 1].url}">Previous: No. ${i}</a>`);
  links.push(`<a href="${base}/cultural-significance/">Cultural Significance series</a>`);
  if (i + 1 < series.length) links.push(`<a rel="next" href="${series[i + 1].url}">Next: No. ${i + 2}</a>`);
  const nav = `<nav class="series-links" aria-label="Cultural Significance articles">${links.join(' ')}</nav>`;
  await fs.writeFile(file, html.replace('</article>', '</article>' + nav));
}
await fs.appendFile(path.join(dir, 'assets/style.css'), `
.series-links{display:flex;flex-wrap:wrap;align-items:center;gap:.25rem 1.25rem;margin-block:1.5rem;border-block:1px solid var(--border);padding-block:.5rem}
.series-links a{display:inline-flex;align-items:center;min-height:44px}
@media print{.series-links{display:none}}
`);
const locations = routes.map(route => `  <url><loc>${siteUrl}${route}</loc></url>`);
await fs.writeFile(path.join(dir, 'sitemap.xml'),
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + locations.join('\n') + '\n</urlset>\n');
