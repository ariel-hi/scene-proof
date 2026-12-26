# One picture, two scene breaks

The moon appears once in each chapter of *The Night Lift*. I’m Ariel from CopySprig. I made this short story and test book with AI assistance so you can check your own ornament in a reader without sharing a manuscript.

[Read online](https://ariel-hi.github.io/scene-proof/epub/) · [EPUB 3](https://ariel-hi.github.io/scene-proof/epub/night-lift-3.epub) · [EPUB 2](https://ariel-hi.github.io/scene-proof/epub/night-lift-2.epub)

## Try the test

1. Open a copy of either book in an EPUB editor. Replace `book/mark.png` with a wide PNG. Keep the same name and path.
2. Read **The button** and **The door**. Look for your picture after the visit to the kitchen and again after the biscuit tin. Check that the title line is still plain and that the chapter change has no picture.
3. If your reader lets you hide images, try it. A short line should remain at each jump in time. Try larger type and a different background too. The web preview inverts the image on dark paper. Your reader may keep its white backing or override the styles.

## How the book works

Both `book/ch1.xhtml` and `book/ch2.xhtml` contain this block between paragraphs.

```html
<div class="scene"><img src="mark.png" width="180" alt="" /><hr /></div>
```

The picture is decorative. The horizontal rule marks the change of scene even without the picture. The stylesheet targets `.scene hr` separately from `hr.title-rule`. The package manifest lists the PNG once. The chapters, styles and picture are all inside the download.

## Make a local copy with Python

From the repository root, use Python 3.9 or later. No extra packages are needed. Choose a trusted static PNG up to 2,000,000 bytes and 4,096 pixels wide, at least as wide as it is tall. The file goes into the book unchanged, including any metadata. Remove private metadata before sharing.

```sh
python epub/make_epub.py my-ornament.png my-proof.epub
python epub/make_epub.py my-ornament.png my-proof-2.epub --version 2
python -B epub/check.py
```

Each run of [the generator](make_epub.py) gives the book a fresh identifier and requires a new output filename. [The checks](check.py) compare the published samples with the generator output, inspect both chapters and the title page, and check that an existing file survives a second run.

I checked both sample files and both versions with a second PNG using [EPUBCheck](https://www.w3.org/publishing/epubcheck/) 5.4.0. All four passed with no errors or warnings. This is a standalone sample. The checks cover book structure. I haven’t tested a physical reader or an export from a writing app.

The [Moonrise artwork and three other ornaments](https://copysprig.com/dividers/#scene-breaks) can be used, resized and recolored in your own print and digital works, including books for sale. No credit required.
