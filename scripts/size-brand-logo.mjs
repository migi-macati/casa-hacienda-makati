import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import sharp from 'sharp';

const original = '/media/2023/07/chm-logo-2.webp';
const compact = '/assets/brand-logo.webp';
// The header renders at 44 CSS pixels. Keep enough detail for a 3x display.
await sharp(join('public', original)).resize({ width: 132 }).webp({ lossless: true })
  .toFile(join('public', compact));

for (const entry of await readdir('public', { recursive: true })) {
  if (!entry.endsWith('.html')) continue;
  const path = join('public', entry);
  const html = await readFile(path, 'utf8');
  const updated = html.replace(/<(?:link|img)\b[^>]*>/gi, tag => {
    if (tag.includes('rel="icon"')) return tag.replace('href="' + original + '"', 'href="' + compact + '"');
    if (tag.includes('alt="Casa Hacienda project logo"')) return tag.replace('src="' + original + '"', 'src="' + compact + '"');
    return tag;
  });
  if (updated !== html) await writeFile(path, updated);
}
