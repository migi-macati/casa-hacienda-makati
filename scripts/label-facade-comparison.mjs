import { readFile, writeFile } from 'node:fs/promises';

const file = 'public/2023/08/12/cultural-significance-no-2/index.html';
const html = await readFile(file, 'utf8');
const imagePath = '/media/2023/08/cs-2.1.webp';
const alt = 'Two colourized views of a long, two-storey house. A garden path leads to the front in the upper photograph. The lower photograph shows the corner and the columns beneath the upper floor.';
const caption = `<figcaption>
<p><strong>About 1910.</strong> Follow the garden path to the people at the entrance. The project labels this view <i lang="es">Casa Principal</i>, or main house.</p>
<p><strong>1926.</strong> Look along the pillars at ground level, then up at the row of windows that turns the corner. The project labels this view <i lang="es">Casa Hacienda</i>, or estate house.</p>
<p>The original article credits both photographs to Ayala Archives at Filipinas Heritage Library and the colourization to Ronnie Seramines. Their connection to the surviving Olympia walls is still under study.</p>
<a href="${imagePath}">Open the full-size comparison</a> · <a href="/about/#olympia-walls">See the Olympia walls in 2021</a>
</figcaption>`;
const figure = /<figure class="wp-block-image alignwide size-large">(<img\b[^>]*>\s*)<\/figure>/g;
const matches = [...html.matchAll(figure)].filter(match => match[1].includes('src="' + imagePath + '"'));
if (matches.length !== 1 || html.includes('id="facade-comparison"')) {
  throw new Error('Expected one unlabelled archival comparison in Cultural Significance No. 2');
}
const [match] = matches;
if (!/\balt="[^"]*"/.test(match[1])) throw new Error('Missing archival comparison image alternative');
const image = match[1].replace(/\balt="[^"]*"/, 'alt="' + alt + '"');
const labelled = '<figure id="facade-comparison" tabindex="-1" class="wp-block-image alignwide size-large">' + image + caption + '</figure>';
const style = `<style>
#facade-comparison{scroll-margin-block-start:6rem}
#facade-comparison figcaption{color:inherit;text-align:start;font-size:1rem;line-height:1.55}
#facade-comparison figcaption p{margin:.65em 0}
#facade-comparison figcaption a{display:inline-flex;align-items:center;min-height:44px}
</style>`;
await writeFile(file, html.replace(match[0], labelled).replace('</head>', style + '</head>'));
