import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const file=readFileSync(new URL('./scene-proof.html',import.meta.url),'utf8');
const js=file.split('<script>')[1].split('</script>')[0];
const {designs,snippet,sample}=runInNewContext(js.split('const $=')[0]+'\nfunction sample('+js.split('function sample(')[1].split('function download(')[0]+'\n({designs,snippet,sample})');

test('six motifs at all three weights retain the plain line in print and forced colors',()=>{
  assert.equal(designs.length,6);
  const variants=new Set();
  for (const {id} of designs) for (const weight of [1,2,3]) {
    const {html,css}=snippet(id,weight);
    assert.equal(html,'<hr class="sprig-'+id+'">');
    assert.ok(css.includes('color: inherit;'));
    assert.ok(css.includes('100% '+weight+'px no-repeat'));
    assert.ok(css.includes('@media print, (forced-colors: active) {'));
    assert.ok(css.includes('border-top: '+weight+'px solid currentColor;'));
    assert.ok(css.includes('::before { display: none; }'));
    variants.add(css);
  }
  assert.equal(variants.size,18);
});

test('standalone sample preserves punctuation, line breaks and Unicode without interpreting markup',()=>{
  const {css,html}=snippet('tide');
  const proof=sample(css,html,['<b>Tea & toast</b>','♫\n新しい朝']);
  assert.ok(proof.includes('&lt;b&gt;Tea &amp; toast&lt;/b&gt;'));
  assert.ok(proof.includes('♫\n新しい朝'));
  assert.ok(proof.includes(css));
  assert.equal(proof.match(/<hr /g).length,1);
  assert.doesNotMatch(proof,/<script|<b>|https?:/);
});

test('no external dependencies, tracking or persistence',()=>{
  assert.doesNotMatch(file,/\ssrc=|@import |\bfetch\(|localStorage|sessionStorage|indexedDB|XMLHttpRequest|document\.cookie/);
  assert.ok(Buffer.byteLength(file)<20000);
  assert.throws(()=>snippet('not-a-motif'));
  assert.throws(()=>snippet('spark',4));
});

test('all three AO3 break tags match scoped work skin CSS with a border and no external files',()=>{
  const skin=readFileSync(new URL('./ao3-scenes.css',import.meta.url),'utf8');
  const doc=readFileSync(new URL('./README.md',import.meta.url),'utf8');
  const classes=[...doc.matchAll(/<hr class="(scene-[a-z]+)" \/>/g)].map(m=>m[1]);
  assert.deepEqual(classes,['scene-moons','scene-gems','scene-daisy']);
  for(const name of classes)assert.ok(skin.includes('#workskin hr.'+name+' {'));
  assert.ok(skin.includes('border: 0.12em solid;'));
  assert.doesNotMatch(skin,/url\(|@import|content:|var\(|<|>/i);
});
