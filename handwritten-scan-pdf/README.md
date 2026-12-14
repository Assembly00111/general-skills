# Handwritten Scan PDF — a Claude skill

Turns a typed PDF (notes, solutions, assignments) into one that looks handwritten, and can also make it look scanned.

## What it does

- **Font:** rewrites the whole document in a handwritten font, either **Kalam** or **Gloria Hallelujah**.
- **Bold:** none. Handwriting has one pen weight.
- **Removed:** the title, author/date line, grouping headings, lines, answer boxes, table borders and page numbers.
- **Maths:** draws equations properly (fractions, matrices, determinants), including any that were showing as raw LaTeX code.
- **Subscripts and superscripts:** x₁, aᵢⱼ and Aᵀ show as real subscripts and superscripts, in running text too.
- **Content:** every word, number, equation and table is kept. Nothing is summarised.
- **Scan effect (optional):** greyscale paper with grain, uneven lighting, a shadow on the binding edge, soft ink, and a small random tilt on each page.

## Add it to Claude (one time)

1. Turn on code execution. Skills don't work without it. It's in **Settings > Capabilities**, called "Code execution and file creation" ("Create and edit files" in the newer layout).
2. Go to **Customize > Skills**, click **+**, then **+ Create skill > Upload a skill**.
3. Upload the zip file as it is. Don't unzip it.
4. The skill appears in your skills list, where you can switch it on or off.

## Use it

1. Start a new chat and attach your PDF.
2. Say something like *"make this handwritten"*.
3. Claude asks which output you want, and which font if you didn't say:
   - **Scanned:** looks like a scan of handwritten pages. The text can't be selected.
   - **Not scanned:** a clean handwritten PDF. The text stays selectable.
   - **Both**
4. You get the PDF(s) back in the chat.

To skip the questions, say it all at once, e.g. *"make this handwritten in Gloria Hallelujah and scanned"*.

You can also ask for changes afterwards, like a rougher or cleaner scan, keeping the title, or bringing back page numbers.

## Limits

- **Text PDFs only.** It needs a PDF with real text in it. A PDF that's already a scan or a photo won't work.
- **Layout.** It's tuned to PDFs exported from Claude Docs. PDFs from elsewhere (Word, slides) may need Claude to check the layout first, which takes an extra step.
- **Scanned output** is images only, so the text can't be searched or copied.

## Files

| File | What it does |
|---|---|
| `SKILL.md` | Instructions Claude follows |
| `scripts/setup.sh` | Installs the fonts, KaTeX and Python packages |
| `scripts/extract.py` | Reads the PDF's headings, paragraphs, lists, equations and tables |
| `scripts/build.py` | Rebuilds the content as a handwritten page |
| `scripts/render.py` | Prints that page to PDF |
| `scripts/scan.py` | Adds the scanner effect |

## Credits

The fonts (Kalam, Gloria Hallelujah) are under the SIL Open Font License, and KaTeX is under the MIT License. All three are installed from npm when the skill runs.
