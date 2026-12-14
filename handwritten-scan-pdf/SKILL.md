---
name: handwritten-scan-pdf
description: Rewrite a typed PDF in a handwritten font (no bold, title, headers or lines; maths rendered), optionally made to look scanned. Use when asked to make a PDF look handwritten or scanned.
---

# Handwritten + scanned PDF

Turns a typed PDF into a clean handwritten version (text still selectable), a scanned-looking copy of it, or both, as the person chooses. Every word, number, equation and table is kept. Nothing gets summarised or reworded.

## What the result looks like

- **Font:** everything is in one handwritten font, Kalam by default or Gloria Hallelujah. That covers text, tables and the letters inside equations.
- **No bold:** there's no bold anywhere, labels like "Question:" and "Answer:" included. Handwriting has one pen weight.
- **Subscripts and superscripts:** x₁, aᵢⱼ, Aᵀ and B⁻¹ show as real subscripts and superscripts, in running text too.
- **Maths:** raw LaTeX in the source (`\frac`, `\begin{bmatrix}`, …) is drawn as real maths with KaTeX. Matrix brackets, determinant bars and augmented-matrix dividers stay. An equation that's too wide wraps at `=` or shrinks. It's never cut off.
- **Removed:**
  - the title and the author/date line
  - section headings that only group questions (e.g. "2023–24 Open book")
  - lines under headings and boxes around answers
  - table grid lines (tables become plain columns)
  - page numbers, headers and footers
- **Kept:** each question's own title, written slightly bigger than the body.
- **Tables:** a table never splits across pages.
- **Scan effect:**
  - greyscale off-white paper with grain and uneven light
  - a shadow on the binding edge and soft, slightly faded ink
  - a small random tilt and shift on each page
  - JPEG pages at about 150 dpi

## Steps

Work on a copy of the upload in the working directory. `S` is this skill's `scripts/` folder.

0. **Ask which output they want**, unless their message already says. Use AskUserQuestion with one question, "Do you want the handwritten PDF scanned?", and three options:
   - **Scanned (Recommended)** — looks like a scan of real handwritten pages; text can't be selected
   - **Not scanned** — clean handwritten PDF; text stays selectable
   - **Both**

   If their message already settles it, skip the question:
   - "scanned", "like a scan" → Scanned
   - "just handwritten", "no scan", "keep it clean" → Not scanned
   - "both", "both versions" → Both

   If no one is there to answer (a scheduled or unattended run), make both and say so.
   Ask this before doing any work, alongside a font question if the font isn't clear: Kalam (default) or Gloria Hallelujah.

1. **Set up once per session:**
   `bash $S/setup.sh hw-assets`
   This installs Kalam, Gloria Hallelujah, KaTeX, PyMuPDF, OpenCV and Playwright. If Chrome/Chromium isn't installed, also run `python3 -m playwright install chromium`.

2. **Check the source.** Render two or three pages with `pdftoppm -r 60 -png` and look at them. Then dump one page's spans with PyMuPDF (font name, size, x, y) to confirm what `extract.py` assumes: a serif font for headings, a mono font for LaTeX, Semibold for bold, and bullets indented further than body text. If the PDF is laid out differently, adjust the thresholds in `extract.py` before going on.
   - If the source is a scan (no text layer), this pipeline doesn't apply. Tell the person.

3. **Extract:**
   `python3 $S/extract.py in.pdf items.json`
   Skim the flow, e.g. print `page kind first-90-chars` for each item, and look for:
   - **Tables PyMuPDF missed.** They show up as runs of short `p` items full of numbers. Rebuild them as `["table", rows, page]` in items.json.
   - **Words joined wrongly across a page break.**
   - **Unicode sub/superscript letters** not in the `SUB`/`SUP` maps (e.g. `ʲ`). Add them there or in build.py's fix-up loop.

4. **Build the page.** Pass `--skip-heading` once for each pattern of grouping headings to drop. Use `--font gloria` if asked for Gloria Hallelujah, and `--keep-title` only if the person wants the title kept.
   `python3 $S/build.py items.json page.html --assets hw-assets --font kalam --skip-heading "\b(open|closed) book\b"`

5. **Render the clean PDF:**
   `python3 $S/render.py page.html "<name> (handwritten).pdf"`

6. **Scan it** (only if they chose Scanned or Both):
   `python3 $S/scan.py "<name> (handwritten).pdf" "<name> (scanned).pdf"`
   - `--strength 0.6` gives a cleaner scan, `1.4` a rougher one.
   - `--seed` changes the tilt of each page.

7. **Check before sending:**
   - `pdffonts` on the clean PDF shows no Bold font.
   - Compare word counts with `pdftotext` between the original and the clean PDF. The only differences should be LaTeX command names, repeated table headers and dropped headings.
   - Look at a few rendered pages for leftover lines, boxes or cut-off equations.
   - If scanned: look at one full-resolution crop of the scanned PDF to make sure subscripts are still easy to read.

8. **Send** only what they chose, with SendUserFile:
   - **Scanned:** the scanned PDF only. Mention in one line that the text can't be selected or searched, and that a clean version is one step away.
   - **Not scanned:** the handwritten PDF only.
   - **Both:** both PDFs.

   Say in a line or two what changed.

## Gotchas

- **Missing symbols:** handwriting fonts lack maths symbols (⇒ ≥ λ ∇ ✓). The font stack falls back to KaTeX_Main/KaTeX_AMS, which looks right next to the handwriting. Don't add a sans-serif fallback ahead of them.
- **Gloria Hallelujah** runs wide, so build.py sets it at 12 pt with 80% subscripts. Kalam is set at 12.5 pt with 72% subscripts.
- **Follow-up tweaks:** for requests like a different font, bringing back page numbers or keeping the title, edit the CSS in `build.py`'s template and rerun steps 4–6. Steps 1–3 don't need repeating.
