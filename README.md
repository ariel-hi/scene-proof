# Scene Proof

A wave between two paragraphs can mark a jump in time. Will a reader still see the break on paper? I’m Ariel from CopySprig. I built Scene Proof so you can compare your own passage on a light page, on a dark page and in a print simulation.

**Free in the browser and offline.** No account required. The editor and its exports are [open source under 0BSD](LICENSE). Save the divider as CSS or save a sample HTML page with your two paragraphs. For a whole book, check the final layout in your publishing software.

[Open Scene Proof in your browser](https://ariel-hi.github.io/scene-proof/) · [Download the standalone editor](https://github.com/ariel-hi/scene-proof/releases/download/v1.1.0/scene-proof.html) · [Preview the 3 px wave on CopySprig](https://copysprig.com/css-dividers/#divider=tide.3.auto.light)

![Illustration of Scene Proof with Tide selected. The same two paragraphs have a dark wave on cream paper, a light wave on purple and a plain black line in the print simulation.](scene-proof.png)

## Try your own passage

Open **Edit the passage** above the three previews. Paste a paragraph on either side of the break, then choose **Tide** and **3 px**. The wave on screen becomes a plain line on paper.

At the foot of the editor, choose **Open Tide at 3 px in CopySprig**. A new tab opens the same divider. You can change the color there or copy a design link for an editor. Your words stay in the original tab.

## Compare the designs before downloading

Open [Tide on dark paper](https://copysprig.com/css-dividers/#divider=tide.3.auto.dark) and [Deco on dark paper](https://copysprig.com/css-dividers/#divider=deco.3.auto.dark). Both use the same 3 px line and follow the surrounding text color. Switch off **Dark preview** to see how the same ornament looks on white.

To ask an editor which break fits a scene, use **Copy design link** in the online preview. The link includes only the design, line weight, color and preview background. Keep the manuscript in the original tab.

## Try it offline

1. Save **scene-proof.html** and open it in a modern browser. Everything runs in that one file.
2. Pick **Tide** and **3 px**. Look at the line between the paragraphs. Try **Deco** to switch the waves to diamonds.
3. Open **Edit the passage** and type two paragraphs. All three panels update together.
4. **Save CSS** gives you the selected rule alone. Put the displayed HTML tag between the paragraphs on your site and include that CSS in your stylesheet.
5. **Save sample HTML** gives you a standalone page with your text and the selected CSS. Open it to check wrapping or print it. It contains no script.

The print panel simulates the fallback. For a final check use print preview on the saved sample. Screen colors depend on your system and stylesheet. Print and forced colors replace the ornament with a solid border in the surrounding text color.

### Example

With the Tide stylesheet loaded, the only extra markup is one thematic break.

```html
<p>At dusk, the last ferry left the island with one passenger.</p>
<hr class="sprig-tide">
<p>By dawn, two sets of footprints crossed the frozen lake.</p>
```

## Test a picture in your ebook reader

[Read The Night Lift](https://ariel-hi.github.io/scene-proof/epub/) or save the story as EPUB 2 or 3. I used one moon in two chapters. Hide the pictures in the web preview and look for the two short lines where the story jumps in time. The long line under the title stays plain.

[Try your own picture in the test book](epub/README.md)

## Scene breaks for AO3

One work skin lets you switch between three ornaments within a chapter. Each one uses an ordinary horizontal rule. When a reader hides the skin, the rule remains.

[Preview Moons, Gems and Daisy](https://copysprig.com/css-dividers/#ao3) · [Open the work skin CSS](ao3-scenes.css)

1. Go to **Skins** and open **My Work Skins**. Create a work skin and give it a title. Copy the entire CSS file into the CSS field and save it.
2. When you edit your work, choose that skin under **Associations**.
3. In the **HTML** editor, put one of these tags on its own line between paragraphs. Preview the chapter before posting.

| Design | HTML |
| --- | --- |
| Moons | `<hr class="scene-moons" />` |
| Gems | `<hr class="scene-gems" />` |
| Daisy | `<hr class="scene-daisy" />` |

The skin follows the surrounding text color. It uses borders and shadows, so you don’t need to host an image. If a change of narrator matters to the story, name the narrator in the text too.

I checked the CSS locally against [AO3’s CSS cleaner](https://github.com/otwcode/otwarchive/blob/25c4171765734d6e776096e65b449c69c39fdcd3/lib/css_cleaner.rb). I haven’t posted a test work on AO3. Reader styles can change how it looks.

## Privacy and reuse

The browser version loads one HTML file from GitHub Pages. The editor runs locally without analytics, external scripts or saved drafts. It does not upload your words. The downloadable editor works without a connection. **Save sample HTML** includes the passage, so check that file before sharing it. **Save CSS** includes just the rule.

To update the browser edition, copy `scene-proof.html` to `docs/index.html` without changes.

Run `node --test test.mjs` with Node.js 20 or later to check all 18 combinations, escaping and offline dependencies. No packages required.

Made for CopySprig at Edamame Makers with AI assistance. The source and exports use [0BSD](LICENSE). You keep the rights to your own text.
