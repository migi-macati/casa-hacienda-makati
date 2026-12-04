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
