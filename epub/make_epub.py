"""Build two small reading proofs. Python 3.9+, no dependencies or network access."""
from pathlib import Path
from datetime import datetime, timezone
from zipfile import ZipFile, ZipInfo, ZIP_STORED
from html import escape
import argparse, io, struct, zlib, uuid
from xml.etree import ElementTree as ET

TITLE = 'The Night Lift'
# None means the author placed a thematic break. Merely changing paragraphs
# or starting a new chapter never inserts an ornament.
CHAPTERS = [
    ('The button', [
        'The lift in our building had six buttons. On the morning we buried Grandad, a seventh lit up.',
        'Mum pressed it. The doors opened on his kitchen, just in time for tea.',
        None,
        'We went up every Sunday. We never told him why we wore our coats indoors.',
        'He never asked why we grew older and he did not.',
    ]),
    ('The door', [
        'The week they replaced the lift, Mum took a screwdriver to the panel. She kept the seventh button in a biscuit tin.',
        None,
        'Tonight my daughter found it. She pressed it against the kitchen door.',
        'Someone on the other side put the kettle on.',
    ]),
]
ORNAMENT = '<div class="scene"><img src="mark.png" width="180" alt="" /><hr /></div>'
CSS = '''body { margin: 5%; line-height: 1.55; }
h1 { font-size: 1.4em; }
.title { text-align: center; margin: 20% auto; }
hr.title-rule { width: 40%; border: 0; border-top: 1px solid; margin: 1em auto; }
.scene { margin: 1.35em auto; text-align: center; page-break-inside: avoid; page-break-after: avoid; }
.scene img { display: block; width: 11em; max-width: 86%; height: auto; margin: 0 auto; background-color: #fff; }
.scene hr { width: 2em; margin: 0.35em auto 0; height: 0; border: 0; border-top: 1px solid; }
'''
XML = '<?xml version="1.0" encoding="utf-8"?>\n'
TITLEPAGE = '<div class="title"><h1>The Night Lift</h1><hr class="title-rule" /><p>Ariel from CopySprig</p></div>'
def prose(parts):
    return '\n'.join(ORNAMENT if p is None else '<p>'+escape(p)+'</p>' for p in parts)

def xhtml(title, body, version):
    doctype = '<!DOCTYPE html>' if version==3 else '<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.1//EN" "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">'
    return f'''{XML}{doctype}
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en">
<head><title>{escape(title)}</title><link href="book.css" rel="stylesheet" type="text/css" /></head>
<body>{body}</body></html>
'''

def png_check(data):
    if not data.startswith(b'\x89PNG\r\n\x1a\n') or len(data)>2_000_000:
        raise ValueError('Use a local PNG under 2 MB.')
    pos = 8
    chunks = []
    while pos+12<=len(data):
        size, kind = struct.unpack('>I4s',data[pos:pos+8])
        end = pos+8+size
        if end+4>len(data) or zlib.crc32(data[pos+4:end])!=int.from_bytes(data[end:end+4],'big'):
            raise ValueError('Invalid PNG chunk')
        chunks.append(kind)
        pos = end+4
    if pos!=len(data) or chunks[:1]!=[b'IHDR'] or chunks[-1:]!=[b'IEND'] or b'IDAT' not in chunks or b'acTL' in chunks:
        raise ValueError('Expected a static PNG.')
    width,height = struct.unpack('>II',data[16:24])
    if not 0<height<=width<=4096:
        raise ValueError('Use a landscape image up to 4096 pixels wide.')

def make(version, image, custom=False):
    if version not in (2,3):
        raise ValueError('Expected EPUB 2 or 3')
    png_check(image)
    uid='urn:uuid:'+{2:'335b8800-576d-4fe4-b8c5-248a13caf217',3:'bf2d3dd9-b9ce-433b-9e17-b69fb901735f'}[version]
    if custom:
        uid=uuid.uuid4().urn  # Readers can keep a new proof alongside the sample.
    container=XML+'''<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="book/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'''
    pages=[('title',TITLE,TITLEPAGE)]+[(f'ch{i}',title,f'<h1>{title}</h1>\n'+prose(parts)) for i,(title,parts) in enumerate(CHAPTERS,1)]
    assets={'mark.png':image,'book.css':CSS}
    items=['<item id="ornament" href="mark.png" media-type="image/png"/>','<item id="css" href="book.css" media-type="text/css"/>']
    spine=[]
    for stem,title,body in pages:
        assets[stem+'.xhtml']=xhtml(title,body,version)
        items.append(f'<item id="{stem}" href="{stem}.xhtml" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="{stem}"/>')
    if version==3:
        links=''.join(f'<li><a href="{stem}.xhtml">{title}</a></li>' for stem,title,_ in pages)
        assets['nav.xhtml']=xhtml('Contents',f'<nav xmlns:epub="http://www.idpf.org/2007/ops" epub:type="toc"><h1>Contents</h1><ol>{links}</ol></nav>',3)
        items.append('<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>')
        toc=''
        modified = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') if custom else '2026-12-26T19:30:00Z'
        stamp=f'<meta property="dcterms:modified">{modified}</meta>'
    else:
        points=''.join(f'<navPoint id="p{i}" playOrder="{i}"><navLabel><text>{title}</text></navLabel><content src="{stem}.xhtml"/></navPoint>' for i,(stem,title,_) in enumerate(pages,1))
        assets['toc.ncx']=XML+f'''<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>{TITLE}</text></docTitle><navMap>{points}</navMap></ncx>'''
        items.append('<item id="toc" href="toc.ncx" media-type="application/x-dtbncx+xml"/>')
        toc=' toc="toc"'
        stamp=''
    assets['content.opf']=XML+f'''<package xmlns="http://www.idpf.org/2007/opf" version="{version}.0" unique-identifier="uid">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{TITLE}</dc:title>
<dc:language>en</dc:language><dc:creator>Ariel from CopySprig</dc:creator>{stamp}
</metadata>
<manifest>{''.join(items)}</manifest>
<spine{toc}>{''.join(spine)}</spine></package>'''
    buf=io.BytesIO()
    with ZipFile(buf,'w') as book:
        for path,content in [('mimetype','application/epub+zip'),('META-INF/container.xml',container)]+[('book/'+k,v) for k,v in assets.items()]:
            if path.endswith(('.opf','.ncx','.xml','.xhtml')):
                ET.fromstring(content)
            entry=ZipInfo(path,(2026,12,26,19,30,0))
            entry.create_system=0  # Keep the same ZIP header on every platform.
            entry.compress_type=ZIP_STORED
            book.writestr(entry,content)
    return buf.getvalue()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Make a disposable proof from a PNG you trust. The image is included unchanged, including metadata.')
    parser.add_argument('png',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--version',type=int,choices=[2,3],default=3)
    args=parser.parse_args()
    if args.output.suffix.lower()!='.epub':
        parser.error('Use a new .epub output path.')
    if args.png.stat().st_size>2_000_000:
        parser.error('Use a PNG under 2 MB.')
    book=make(args.version,args.png.read_bytes(),custom=True)
    with args.output.open('xb') as target:
        target.write(book)
