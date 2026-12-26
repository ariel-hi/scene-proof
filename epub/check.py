"""Run from a checkout with python -B epub/check.py. No external packages."""
from pathlib import Path
import io, subprocess, sys, tempfile, zipfile
from xml.etree import ElementTree as ET
sys.dont_write_bytecode=True
from make_epub import make, CHAPTERS, CSS, ORNAMENT, prose

HERE=Path(__file__).resolve().parent
DOCS=HERE.parent/'docs/epub'
image=(DOCS/'mark.png').read_bytes()
page=(DOCS/'index.html').read_text(encoding='utf8')
assert page.count(ORNAMENT)==2 and page.count('class="title-rule"')==1
assert all(prose(parts) in page for _,parts in CHAPTERS)
assert all(line in page for line in CSS.splitlines()[3:])
assert '#plain:checked) .scene img{display:none}' in page
assert '<script' not in page and '<form' not in page

def check(data, version, graphic):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert not z.testzip() and len(z.namelist())==len(set(z.namelist()))
        first=z.infolist()[0]
        assert first.filename=='mimetype' and first.compress_type==zipfile.ZIP_STORED
        assert z.read('mimetype')==b'application/epub+zip'
        assert [p for p in z.namelist() if p.endswith('.png')]==['book/mark.png']
        assert z.read('book/mark.png')==graphic
        assert z.read('book/book.css').decode()==CSS
        opf=ET.fromstring(z.read('book/content.opf'))
        assert opf.get('version')==str(version)+'.0'
        items=opf.findall('.//{*}item')
        assert len([i for i in items if i.get('media-type')=='image/png'])==1
        assert {'book/'+a.get('href') for a in items}==set(z.namelist())-{'mimetype','META-INF/container.xml','book/content.opf'}
        title=ET.fromstring(z.read('book/title.xhtml'))
        assert len(title.findall('.//{*}hr'))==1 and title.find('.//{*}hr').get('class')=='title-rule'
        assert not title.findall('.//{*}img')
        for ix in [1,2]:
            chapter=ET.fromstring(z.read(f'book/ch{ix}.xhtml'))
            body=chapter.find('{*}body')
            assert len(body.findall('.//{*}img'))==len(body.findall('.//{*}hr'))==1
            mark=body.find('{*}div')
            assert mark.get('class')=='scene' and mark.find('{*}hr') is not None
            img=mark.find('{*}img')
            assert img.get('src')=='mark.png' and img.get('alt')==''
            blocks=[None if c.tag.endswith('}div') else c.text for c in list(body)[1:]]
            assert blocks==CHAPTERS[ix-1][1]
        return opf.find('.//{*}identifier').text

for version in (2,3):
    path=DOCS/f'night-lift-{version}.epub'
    assert path.name in page
    assert path.read_bytes()==make(version,image)
    uid=check(path.read_bytes(),version,image)
    assert uid!=check(make(version,image,custom=True),version,image)
    print('EPUB',version,'has two authored breaks, one graphic and one separate title rule.')
for bad in [b'',b'<svg/>',image[:-17],image[:76]+b'X'+image[77:]]:
    try:
        make(3,bad)
    except ValueError:
        continue
    raise AssertionError('Expected a damaged or non-PNG input to fail')
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'proof.epub'
    args=[sys.executable,'-B',str(HERE/'make_epub.py'),str(DOCS/'mark.png'),str(out)]
    subprocess.run(args,check=True)
    original=out.read_bytes()
    check(original,3,image)
    assert subprocess.run(args,capture_output=True).returncode!=0
    assert out.read_bytes()==original
print('Rejected invalid samples and preserved an existing output.')
