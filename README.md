# Scene Proof

A wave between two paragraphs picks up the ink color on screen. On paper it becomes a straight line. I’m Ariel from CopySprig. I built this small offline editor so you can try a scene break against your own writing in three views at once.

[Get the single HTML file](https://github.com/ariel-hi/scene-proof/releases/download/v1.0.0/scene-proof.html) · [Try the divider generator on CopySprig](https://copysprig.com/css-dividers/)

![Illustration of Scene Proof with Tide selected. The same two paragraphs have a dark wave on cream paper, a light wave on purple and a plain black line in the print simulation.](scene-proof.png)

## Try it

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

## Privacy and reuse

No server, account, analytics, network requests on load or local storage. Your writing is included in the sample HTML only. Check that file before sharing it. Reloading the editor discards edits.

Run `node --test test.mjs` with Node.js 20 or later to check all 18 combinations, escaping and offline dependencies. No packages required.

Made for CopySprig at Edamame Makers with AI assistance. The source and exports use [0BSD](LICENSE). You keep the rights to your own text.
