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

test('the browser edition is identical to the standalone tool and opens editing before previews',()=>{
  const page=readFileSync(new URL('./docs/index.html',import.meta.url),'utf8');
  assert.equal(page,file);
  assert.match(file,/<meta name="robots" content="noindex">/);
  assert.match(file,/connect-src 'none'/);
  assert.match(file,/form-action 'none'/);
  assert.match(file,/spellcheck="false"/);
  assert.ok(file.indexOf('Edit the passage')<file.indexOf('<main class="grid">'));
  assert.match(file,/id="online"[^>]+target="_blank"[^>]+rel="noopener"/);
});
test('the online link passes only a recognized design and weight for all 18 combinations',()=>{
  const {editorLink}=runInNewContext(js.split('const $=')[0]+'\n({editorLink})');
  for(const {id} of designs)for(const weight of [1,2,3]){
    assert.equal(editorLink(id,weight),'https://copysprig.com/css-dividers/#divider='+id+'.'+weight+'.auto.light');
  }
  for(const args of [['tide','3&text=private'],['test',1],['orbit',4],['deco',0],['<i>',1]])assert.throws(()=>editorLink(...args));
  assert.doesNotMatch(js,/\blocation\b|history\.|\.submit\(|sendBeacon|new Function/);
  assert.equal((js.match(/\.href\s*=/g)||[]).length,2);
  assert.match(js,/\.href=editorLink\(id,weight\)/);
});

test('Save CSS and Save sample HTML keep separate payloads through the download buttons',async()=>{
  const written=[];
  const isolated=js.slice(js.indexOf('function sample('),js.indexOf('for(const field of fields)'));
  for(const {id} of designs)for(const weight of [1,2,3]){
    const code=snippet(id,weight);
    const state={};
    const anchor={click(){written.push([this.download,state.blob]);},remove(){}};
    const download=runInNewContext(isolated+'\ndownload',{
      document:{createElement:()=>anchor,body:{append(){}}},Blob,
      URL:{createObjectURL(value){state.blob=value;return 'blob:local';}},
      setTimeout(){},current:()=>code,
      fields:[{value:'Private passage <i> & 雪'},{value:'Second paragraph.'}],
      form:{elements:{motif:{value:id},weight:{value:String(weight)}}}
    });
    download(false);
    download(true);
    const [[style,css],[example,html]]=written.splice(0);
    assert.equal(style,'sprig-'+id+'-'+weight+'px.css');
    assert.equal(example,'sprig-'+id+'-'+weight+'px.html');
    assert.equal(await css.text(),code.css+'\n');
    assert.equal(await html.text(),sample(code.css,code.html,['Private passage <i> & 雪','Second paragraph.']));
    assert.doesNotMatch(await html.text(),/<script|<i>|https?:/);
  }
});
