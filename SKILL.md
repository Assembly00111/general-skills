---
name: exam-prep-notes
description: Build complete exam-prep notes from course files (handout, past papers, slides, textbooks): syllabus map, chapter notes, solved past papers, diagrams, formula sheet, mock, PDF.
---

# Exam prep notes from course materials

Use when the user has an exam coming up and gives (or connects a folder with) a course handout, past papers, lecture slides (possibly from another year or college) and textbooks, and wants everything needed for the exam. The deliverable is one living study doc plus a PDF. Time is usually short, so get the first useful section out fast and keep going while they read.

## 0. Intake (first few minutes)
- Ask only what isn't in the files: exam date/time and format (open/closed book, marks, duration). Read these from the handout if they are there, and flag any mismatch with what the user said (e.g. handout date differs).
- Note the provenance of every source: the current instructor's slides, an older session's slides (a guide to emphasis, not proof of this year's syllabus), another college's slides, and textbooks. **The handout defines the syllabus. If sources disagree on a fact, the current professor's material wins; give the other value beside it and say where it came from.**
- List which referenced textbooks are missing from the folder.

## Coverage: the union of all sources, every claim cited
- **The notes must cover the union of all sources, not their intersection.** If a topic, point, formula, advantage or example appears in any one source (handout, any slide set, any textbook, any past paper), it goes in. Merge overlapping points once; don't drop a point because only one source has it.
- **Never fill a gap from memory.** For a syllabus topic that none of the user's files cover:
  1. Search for a source the user can also open freely: open textbooks, NPTEL/IIT lecture notes, university course notes (.edu / .ac.in), OpenStax, open-access papers, publisher sample chapters. Prefer the books named in the handout's reference list when a legitimate copy or chapter is reachable.
  2. Fetch it and write that section from it.
  3. Cite it right there: `Source: <title, author, section/page> — <link>`.
  4. If no accessible source turns up, say so plainly ("No accessible source found; check with your notes or the professor"). Then either skip the topic or give a clearly marked short outline, never confident detail.
- Cite your own sources too: book + PDF page, slide deck + slide number, paper + question number. Every section ends with a short Sources line.

## 1. Read everything properly
- Stage files from the user's folder; extract text with `pdftotext -layout`.
- Image-only slides or scanned books: render page thumbnails/contact sheets to see what they contain, and OCR the chapters that matter with `tesseract`. Find chapter boundaries by rendering a few pages.
- Read every past paper in full. Render figure pages (e.g. CNC drawings) at high resolution and look at them.
- Note each textbook's end-of-chapter exercises/problems for the syllabus chapters (they are used in step 3.8).
- Track work with a task list: Phase 1 → chapter notes → revision pack → verify numericals.

## 2. Phase 1: syllabus map (reply in chat, then wait for "go")
- Table: Topic | Where it is (book + chapter/section, PDF pages, slide deck, or the external source found) | Times asked across all papers | Question type | Priority.
- Question-pattern analysis: paper structure and mark split; repeats (especially topics asked in every compre); topics never asked; likely surprises (new modules).
- Hour-by-hour study plan up to the exam, with sleep, a timed mock and a final formula-sheet slot.
- Flag gaps: missing books, topics that needed an external source, scanned books that needed OCR.

## 3. Phase 2: the study doc (create from the Docs type; one section per call so it fills while they read)
Skeleton first: How to use · one section per module · Final revision. Send a one-line "section N is ready" message after the first section so they can start.

For each chapter:
1. Big picture plus a comparison table of the processes/concepts.
2. Core theory, merged from all sources: principle, mechanism, equipment, parameters with trends ("X ↑ → Y ↑ then falls"), advantages/limitations, applications. Include every point from the professor's slides, including slide-listed advantages and disadvantages.
3. **Every formula as a LaTeX block, with a one-line `*Where:*` legend directly under it** (symbol = meaning (units)). Write out derivations step by step where papers ask for them or the slides derive them. That includes "an optimum exists" claims: derive the optimum.
4. **Every past-paper question quoted verbatim** in a blockquote: `> **Q (Compre 2023-24, Q16, 5 marks):** …`. Put it just above its model answer. If a topic was asked in several papers, quote them together. For figure-based questions, describe the figure and point to the paper page.
5. Worked numericals for every past-paper numerical, step by step with units. **Recompute every number in Python before writing it.** If the paper is ambiguous (unstated model, inconsistent drawing), state the assumption, give the alternative, and mark it "my reconstruction, check against your tutorial key".
6. Quality parameters (what is measured, what controls it, how each input moves it) under each process individually.
7. Likely questions plus common traps (units, parallel vs series, which valency, same letter meaning different things).
8. **End-of-chapter practice from the textbooks:** at the end of each chapter add a "Textbook practice" list of useful exercise problems from the end of the matching textbook chapters. Pick the ones closest to past-paper style, especially numericals. Quote each one verbatim with its source (`G&M Ex 6.9, p.406`). Give a worked solution (numbers checked in Python), or at least the final answer and method. Skip duplicates of past-paper questions.

**Typography in running text (not only in formula blocks):** write real subscripts and superscripts everywhere in prose, tables, legends, worked solutions, quotes, comment replies and diagram labels. Never use caret or underscore notation like `F^{3/4}`, `h_w`, `10^-6`, `m^2` or `SiH4`.
- Use Unicode where it exists: x², m³, 10⁻⁶, H₂O, SiH₄, Fe²⁺, V₀, K₁, °C, µm, ×, −, √, ≈, ∝.
- Where Unicode has no character (letter subscripts like the w in h_w, fractional powers like ¾), write HTML `<sub>`/`<sup>` in the doc (h<sub>w</sub>, F<sup>3/4</sup>), or put the expression in a short LaTeX block.
- In the PDF build, convert any leftover `x^{a}` or `x_{b}` in text to `<sup>`/`<sub>` before printing. Check a page by eye.

Diagrams: add an SVG diagram (Docs widget) for every mechanism or set-up a student is expected to draw (machine set-ups, mechanisms, process steps, comparison panels, block diagrams). Put each one right where its topic is discussed. Title each diagram with its takeaway; label every part. After publishing, screenshot each diagram and fix overlaps or labels cut off at the edge.

## 4. Phase 3: final revision section
- Formula sheet table (formula + units/notes) and a full **symbol legend**, grouped by topic, with a warning about letters that change meaning between topics.
- Rapid quiz (~25 Qs, answers below).
- Full mock paper in the exact format and mark split of the latest paper, with a marking scheme and computed answers.
- Sources list: every file and external link used.

## 5. Iterate from comments (this is where much of the value comes from)
The user will comment on the doc while studying. For each comment sent to you: read the thread, then act.
- Question → answer in the thread (short, exam-oriented, with a source if you used one).
- Change, correction, "add the formula" or "add diagrams" → edit the doc (or the diagram's label) and reply with what changed.
- "Check this figure" → cross-check slides vs textbook vs web sources, cite each, prefer the professor's figure in the notes and give the others beside it.
- Keep requested additions where the topic lives, not in a separate section. If someone added a combined section, split it into the right places.

## 6. PDF with comment answers in the footers
1. Export the doc as HTML (the text) and as PDF (it carries the diagram images). Extract the diagram PNGs in order with `pdfimages -png`; they match the `<figure data-embed>` order in the HTML.
2. Rebuild the HTML: replace LaTeX code blocks with KaTeX `renderToString` (displayMode), replace figures with the PNGs, fix any leftover caret/underscore notation in text, add simple print CSS.
3. Query all comment threads. For each answered thread, insert a red marker `[Cn]` after its anchor text.
4. Print with headless Chrome (`--print-to-pdf --no-pdf-header-footer`). Find which page each marker lands on (pdfplumber).
5. With pypdf + reportlab, scale each page that has notes just enough to fit a footer block, then draw "Q: … A: …" for each marker on that page. Condense very long replies.
6. Send the PDF. Check a page with a formula, a diagram and a footer first.

## Rules of thumb
- Union, not intersection. Nothing from memory without a source you can link.
- Never present a reconstructed or assumed answer as certain.
- Finish the high-priority topics (asked in every paper) first and in full depth; low-priority topics get short notes.
- Keep chat replies to a line or two; the content goes in the doc.
