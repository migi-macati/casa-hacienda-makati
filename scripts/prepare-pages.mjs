import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';

const site = new URL(process.argv[2]);
const base = site.pathname.replace(/\/$/, '');
const siteUrl = site.origin + base;
const dir = 'public';
const indexFile = path.join(dir, 'search-index.json');
const rows = JSON.parse(await fs.readFile(indexFile, 'utf8'));
const publishedRoutes = new Set(rows.map(row => row.url));
const legacyHost = 'casahaciendamakati.wordpress.com';
const legacyMediaHost = 'casahaciendamakati.files.wordpress.com';

function replaceLegacyTextURLs(text) {
  for (const route of publishedRoutes) {
    text = text.replaceAll('https://' + legacyHost + route, siteUrl + route);
  }
  return text;
}

function retireLegacyLinks(html, entry) {
  // Original URLs remain in the locked source records; the public site does
  // not link back to the legacy archive or depend on it for gallery fallbacks.
  let result = html
    .replace(/<div class="original">[\s\S]*?<\/div>/g,
      '<div class="original">Originally published by Casa Hacienda Makati.</div>')
    .replace(/<a\b[^>]*href="https:\/\/casahaciendamakati\.wordpress\.com\/?"[^>]*>Original WordPress archive ↗<\/a>/g, '')
    .replace(/<a href="https:\/\/casahaciendamakati\.wordpress\.com\/2023\/10\/21\/history-of-barrio-olimpia-makati-rizal\/img_[0-9_]+\/"(\s*>)<img src="([^"]+)"/g,
      (all, close, media) => {
        if (!media.startsWith(base + '/media/')) throw Error('Gallery fallback not local: ' + entry);
        return '<a href="' + media + '"' + close + '<img src="' + media + '"';
      })
    .replace(/href="https:\/\/casahaciendamakati\.wordpress\.com(\/[^"#?]*)(#[^"]*)?"/g,
      (all, route, fragment = '') => {
        if (!publishedRoutes.has(route) && route !== '/') throw Error('Unmapped legacy destination in ' + entry + ': ' + route);
        return 'href="' + base + route + fragment + '"';
      });
  result = replaceLegacyTextURLs(result);
  if (result.includes(legacyHost) || result.includes(legacyMediaHost))
    throw Error('Legacy WordPress reference remains in ' + entry);
  return result;
}
const oldOrigin = 'https://casa-hacienda-makati.vercel.app';

// The committed HTML is the migration source record; remove its obsolete
// preview notice from every deployed document without altering source locks.
const previewNotice = '<div class="notice">Migration preview · The original WordPress site remains online during review</div>';
let noticesRemoved = 0;
for (const entry of await fs.readdir(dir, { recursive: true })) {
  if (!/\.(html|xml|txt)$/.test(entry)) continue;
  const file = path.join(dir, entry);
  const original = await fs.readFile(file, 'utf8');
  if (entry.endsWith('.html')) {
    const occurrences = original.split(previewNotice).length - 1;
    if (occurrences > 1) throw new Error('Duplicate legacy preview notice in ' + entry);
    noticesRemoved += occurrences;
  }
  let result = original
    .replaceAll(previewNotice, '')
    .replace(/(\b(?:href|src|data)=["'])\/(?!\/)/gi, '$1' + base + '/')
    .replaceAll('fetch("/search-index.json")', 'fetch("' + base + '/search-index.json")')
    .replaceAll(oldOrigin, siteUrl)
    .replaceAll('https://migi-macati.github.io/casa-hacienda-makati', siteUrl);
  if (entry.endsWith('.html') && result.includes('Migration preview · The original WordPress site remains online during review')) {
    throw new Error('Obsolete preview wording remains in ' + entry);
  }
  if (entry.endsWith('.html')) result = retireLegacyLinks(result, entry);
  await fs.writeFile(file, result);
}

console.log(`Publication QA: removed ${noticesRemoved} obsolete migration-preview notices.`);

for (const row of rows) {
  row.url = base + row.url;
  row.text = replaceLegacyTextURLs(row.text);
  if (row.text.includes(legacyHost) || row.text.includes(legacyMediaHost))
    throw Error('Legacy URL remains in published search index');
}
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
