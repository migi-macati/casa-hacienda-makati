import { readFile, writeFile } from 'node:fs/promises';

const notes = [
  {
    slug: 'cultural-significance-no-7',
    anchor: '8,600 sqm',
    title: 'How many children lived at Casa Quinta?',
    text: 'The government pamphlet counted 226 residents in 1921. It describes about two hectares of leased grounds. Its figures do not establish the 8,600-square-metre boundary or the estimate of 600 children served over several years in the original article.',
    source: 'The Government Orphanage (1921), p. 7',
    url: 'https://archive.org/details/governmentorphan00philrich/page/7/mode/1up',
  },
  {
    slug: 'cultural-significance-no-7-2',
    anchor: 'February 18, 197',
    title: 'When did the repairs finish?',
    text: 'The year printed as “197” in the original article is 1917. The Philippine Health Service took charge of rebuilding Casa Quinta on January 15 and finished on February 18. Work on the superintendent’s quarters ran from April 23 to June 4. The report for 1917 was printed in 1918. It gives no ranking for the two buildings and does not identify either as the structure surviving in Olympia.',
    source: 'Report of the Philippine Health Service for 1917, pp. 153–154',
    url: 'https://archive.org/details/acw9791.1917.001.umich.edu/page/153/mode/1up',
  },
];

for (const note of notes) {
  const path = 'public/2023/10/21/' + note.slug + '/index.html';
  const html = await readFile(path, 'utf8');
  const boundary = '</header><article class="content">';
  if (!html.includes(note.anchor) || html.split(boundary).length !== 2 || html.split('</article>').length !== 2) {
    throw new Error('Original article or annotation boundary changed: ' + path);
  }
  const link = '<p><a href="#editorial-note">Read the historical correction</a></p>';
  const box = '<section id="editorial-note" tabindex="-1" style="scroll-margin-block-start:6rem" aria-labelledby="editorial-note-heading"><h2 id="editorial-note-heading">Editorial note · ' +
    note.title + '</h2><p>' + note.text + '</p><p><a href="' + note.url + '">' + note.source + '</a></p></section>';
  if (html.includes('id="editorial-note"')) {
    if (!html.includes(box) || !html.includes(link)) throw new Error('Annotation changed: ' + path);
    continue;
  }
  await writeFile(path, html.replace(boundary, link + boundary).replace('</article>', box + '</article>'));
}
