import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const html=readFileSync('public/index.html','utf8');
const manifest=JSON.parse(readFileSync('media-manifest.json','utf8'));
const allowed=['/media/2024/04/img_20220512_094136.webp','/media/2023/10/2021.webp','/media/2023/10/cs-logo-1.webp'];
function validate(s){
  const fields=s.match(/<div class="field-notes"[\s\S]*?<\/section>/)?.[0];
  assert.ok(fields,'field notes present');
  const photos=[...fields.matchAll(/<img\b[^>]*src="([^"]+)"[^>]*>/g)];
  assert.deepEqual(photos.map(p=>p[1]),allowed.slice(0,2));
  for(const p of photos){
    assert.ok(manifest.assets.some(a=>a.path===p[1]));
    assert.match(p[0],/alt="[^"]+"/);
    assert.match(p[0],/loading="lazy"/);
    assert.match(p[0],/width="\d+" height="\d+"/);
  }
  assert.ok(fields.includes('not its present condition or proof of the building’s historical identity'));
  assert.ok(fields.includes('not a surveyed boundary'));
  assert.ok(s.includes('spacing is not proportional to elapsed years'));
  assert.ok(s.includes('src="'+allowed[2]+'"'));
  const contact=s.match(/<section class="wrap contact-section"[\s\S]*?<\/section>/)?.[0];
  assert.ok(contact);
  assert.match(contact, /href="https:\/\/m\.me\/casahaciendamakati" target="_blank" rel="noopener noreferrer"/);
  assert.match(contact, /href="https:\/\/facebook\.com\/casahaciendamakati"/);
  assert.ok(s.includes('href="#contact"'));
  assert.doesNotMatch(contact, /<iframe|<script|<form/);
  assert.equal((s.match(/<article class="card"/g)||[]).length,13);
  assert.ok(s.includes('noindex,nofollow'));
}
validate(html);
for(const [before,after] of [
  [allowed[0],'/media/unknown.webp'],
  ['alt="Weathered brick pillars','alt="" data-unused="Weathered brick pillars'],
  ['not its present condition or proof of the building’s historical identity','proof of historical identity'],
  ['not a surveyed boundary','a surveyed boundary'],
  ['spacing is not proportional to elapsed years','scale in years'],
  ['https://m.me/casahaciendamakati','https://m.me/unverified'],
  ['href="#contact"','href="#missing"'],
  ['noindex,nofollow','index,follow'],
]){assert.ok(html.includes(before)); assert.throws(()=>validate(html.replace(before,after)),before);}
console.log('Homepage photo provenance, contact, visual chronology and privacy: 8 fail-closed fixtures PASS.');
