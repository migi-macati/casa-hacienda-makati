import fs from 'node:fs/promises';
import path from 'node:path';

const root = 'public';
const target = 'https://casahaciendamakati.github.io';
let count = 0;
for (const entry of await fs.readdir(root, { recursive: true })) {
  if (!entry.endsWith('.html')) continue;
  const route = entry === '404.html' ? '/' : '/' + entry.replace(/index\.html$/, '');
  if (!/^\/[a-zA-Z0-9_./-]*$/.test(route) || route.split('/').includes('..')) {
    throw new Error('Unexpected legacy route: ' + entry);
  }
  const url = target + route;
  const redirect = entry === '404.html' ? '' :
    '<meta http-equiv="refresh" content="0; url=' + url + '">' +
    '<script>location.replace(' + JSON.stringify(url) + '+location.search+location.hash);</script>';
  const html = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">' +
    '<meta name="viewport" content="width=device-width, initial-scale=1">' +
    '<meta name="robots" content="noindex,follow"><link rel="canonical" href="' + url + '">' +
    redirect + '<title>Casa Hacienda de San Pedro Macati</title></head><body><main>' +
    '<h1>Casa Hacienda de San Pedro Macati</h1><p>Our official website has moved.</p>' +
    '<p><a href="' + url + '">Continue to the official website</a></p></main></body></html>\n';
  await fs.writeFile(path.join(root, entry), html);
  count++;
}
if (count < 17) throw Error('Unexpected legacy HTML route count: ' + count);
console.log('Prepared ' + count + ' legacy entrypoints. Non-HTML assets preserved.');
