import { readFile, writeFile } from 'node:fs/promises';

const file = 'public/about/index.html';
const html = await readFile(file, 'utf8');
const figures = [...html.matchAll(/<figure\b[^>]*>\s*<img\b[^>]*>\s*(?:<figcaption>[^<]*<\/figcaption>\s*)?<\/figure>/g)]
  .map(match => match[0])
  .filter(figure => figure.includes('src="/media/2023/10/2021.webp"'));
if (figures.length !== 1) throw new Error('Expected one 2021 Olympia drone photograph on About');

const caption = 'July 12, 2021. The project marked the roofless rooms beside the Pasig. The large building to their right faces Sultana Street.';
const alt = 'Aerial view with the river on the left. A yellow pin marks open rooms divided by masonry walls beside a much larger roofed building.';
const [figure] = figures;
const original = '<figure class="wp-block-image size-large">';
const anchored = '<figure id="olympia-walls" tabindex="-1" style="scroll-margin-block-start:6rem" class="wp-block-image size-large">';
if (figure.startsWith(original) && !html.includes('id="olympia-walls"') && !figure.includes('<figcaption>')) {
  const updated = figure.replace(original, anchored)
    .replace(/\balt="[^"]*"/, 'alt="' + alt + '"')
    .replace('</figure>', '<figcaption>' + caption + '</figcaption></figure>');
  if (!updated.includes('alt="' + alt + '"')) throw new Error('Missing image alternative');
  await writeFile(file, html.replace(figure, updated));
} else if (!figure.startsWith(anchored) || !figure.includes('alt="' + alt + '"') ||
           !figure.includes('<figcaption>' + caption + '</figcaption>')) {
  throw new Error('Unexpected Olympia figure markup');
}
