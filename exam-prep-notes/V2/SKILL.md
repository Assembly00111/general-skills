---
name: exam-prep-notes
description: Build complete exam-prep notes from course files (handout, past papers, slides, textbooks): syllabus map, chapter notes, solved past papers, diagrams, formula sheet, mock, PDF. Works in any agent; uses richer tools when present.
---

# Exam prep notes from course materials

Use when the user has an exam coming up and gives (or connects a folder with) a course handout, past papers, lecture slides (possibly from another year or college) and textbooks, and wants everything needed for the exam. The deliverable is a set of study notes plus a PDF. Time is usually short, so get the first useful section out fast and keep going while they read.

This skill is written to work in any AI agent or chat assistant (Claude, ChatGPT, Gemini, Cursor, Copilot, local models, etc.). Before starting, check which capabilities you have and pick the matching mode for each step.

## Capability check (do this silently, first)

| Capability | If you have it | If you don't |
| --- | --- | --- |
| Read the user's files / folder | Read everything directly | Ask the user to upload or paste: handout first, then past papers, then slides/textbook chapters |
| Shell / code execution | Extract text (`pdftotext`), OCR scans (`tesseract`), verify every number in Python, build the PDF with `scripts/build_pdf.py` | Do arithmetic step by step and show it; mark numbers "verify on a calculator"; give the user the build command to run locally |
| Web search / fetch | Fill syllabus gaps from accessible sources and cite them | List the gaps and suggest where the user can find each (NPTEL lecture, named textbook chapter) |
| A living document tool (e.g. Claude Docs, Google Docs, Notion connector) | Write the notes there, one section per call, so the user reads while you write | Write Markdown files: `study/00_plan.md`, `study/01_<module>.md` …, `study/99_revision.md`. In chat-only mode, send one chapter per message |
| Inline comments on the doc | Answer questions in the comment thread; make requested edits in place | Ask the user to add lines starting `?? ` in the Markdown files, or to ask in chat quoting the line. Answer under the line as `> **Answer:** …` and log each Q&A to `study/comments.json` |
| Diagram tool (widgets, image generation, SVG) | Draw labelled SVG diagrams in place | Write Mermaid blocks or standalone `.svg` files in `study/diagrams/` and embed them; if nothing renders, give a clear text description and an ASCII sketch the student can redraw |
| Task list / progress tracker | Track phases there | Keep a short checklist at the top of `00_plan.md` |

Never pretend to have a capability. Say once, briefly, which mode you're in if it limits the output (e.g. "No web access here: gaps are listed for you to fill").

## 0. Intake (first few minutes)
- Ask only what isn't in the files: exam date/time and format (open/closed book, marks, duration). Read these from the handout if they are there, and flag any mismatch with what the user said (e.g. handout date differs).
- Note the provenance of every source: the current instructor's slides, an older session's slides (a guide to emphasis, not proof of this year's syllabus), another college's slides, and textbooks. **The handout defines the syllabus. If sources disagree on a fact, the current professor's material wins; give the other value beside it and say where it came from.**
- List which referenced textbooks are missing.

## Coverage: the union of all sources, every claim cited
- **The notes must cover the union of all sources, not their intersection.** If a topic, point, formula, advantage or example appears in any one source (handout, any slide set, any textbook, any past paper), it goes in. Merge overlapping points once; don't drop a point because only one source has it.
- **Never fill a gap from memory.** For a syllabus topic that none of the user's files cover:
  1. Search for a source the user can also open freely: open textbooks, NPTEL/IIT lecture notes, university course notes (.edu / .ac.in), OpenStax, open-access papers, publisher sample chapters. Prefer the books named in the handout's reference list when a legitimate copy or chapter is reachable.
  2. Fetch it and write that section from it.
  3. Cite it right there: `Source: <title, author, section/page> — <link>`.
  4. If no accessible source turns up (or you have no web access), say so plainly ("No accessible source found; check with your notes or the professor"). Then either skip the topic or give a clearly marked short outline, never confident detail.
- Cite the user's own sources too: book + PDF page, slide deck + slide number, paper + question number. Every section ends with a short Sources line.

## 1. Read everything properly
- Extract text from PDFs. For image-only slides or scanned books, look at the pages and OCR the chapters that matter. Find chapter boundaries by checking a few pages.
- Read every past paper in full, including figure pages (e.g. drawings in CNC questions).
- Note each textbook's end-of-chapter exercises/problems for the syllabus chapters (used in step 3.8).

## 2. Phase 1: syllabus map (send it, then wait for "go")
- Table: Topic | Where it is (book + chapter/section, PDF pages, slide deck, or the external source found) | Times asked across all papers | Question type | Priority.
- Question-pattern analysis: paper structure and mark split; repeats (especially topics asked in every final exam); topics never asked; likely surprises (new modules).
- Hour-by-hour study plan up to the exam, with sleep, a timed mock and a final formula-sheet slot.
- Flag gaps: missing books, topics that needed an external source, scanned books that needed OCR.

## 3. Phase 2: chapter notes
Write the skeleton first (How to use · one section per module · Final revision), then fill one chapter at a time, highest priority first. Tell the user as soon as the first chapter is readable.

For each chapter:
1. Big picture plus a comparison table of the processes/concepts.
2. Core theory, merged from all sources: principle, mechanism, equipment, parameters with trends ("X ↑ → Y ↑ then falls"), advantages/limitations, applications. Include every point from the professor's slides, including slide-listed advantages and disadvantages.
3. **Every formula as a display LaTeX block (`$$ … $$` or a ```latex block), with a one-line `*Where:*` legend directly under it** (symbol = meaning (units)). Write out derivations step by step where papers ask for them or the slides derive them. That includes "an optimum exists" claims: derive the optimum.
4. **Every past-paper question quoted verbatim** in a blockquote: `> **Q (Final 2023-24, Q16, 5 marks):** …`. Put it just above its model answer. If a topic was asked in several papers, quote them together. For figure-based questions, describe the figure and point to the paper page.
5. Worked numericals for every past-paper numerical, step by step with units. **Recompute every number in code before writing it** (or, with no code tool, show the arithmetic and mark it "verify"). If the paper is ambiguous (unstated model, inconsistent drawing), state the assumption, give the alternative, and mark it "my reconstruction, check against your tutorial key".
6. Quality/performance parameters (what is measured, what controls it, how each input moves it) under each process individually.
7. Likely questions plus common traps (units, parallel vs series, sign conventions, same letter meaning different things).
8. **End-of-chapter practice from the textbooks:** a "Textbook practice" list of useful exercise problems from the matching textbook chapters. Pick the ones closest to past-paper style, especially numericals. Quote each verbatim with its source (`Ghosh & Mallik Ex 6.9, p.406`). Give a worked solution, or at least the final answer and method. Skip duplicates of past-paper questions.
9. **Diagrams** for every mechanism or set-up a student is expected to draw (machine set-ups, mechanisms, process steps, block diagrams). Place each one where its topic is discussed, title it with its takeaway and label every part. If you can view the rendered result, check for overlapping or clipped labels.

**Typography in running text (not only in formula blocks):** write real subscripts and superscripts everywhere in prose, tables, legends, worked solutions, quotes, comment answers and diagram labels. Never use caret or underscore notation like `F^{3/4}`, `h_w`, `10^-6`, `m^2` or `SiH4` in text.
- Use Unicode where it exists: x², m³, 10⁻⁶, H₂O, SiH₄, Fe²⁺, V₀, K₁, °C, µm, ×, −, √, ≈, ∝.
- Where Unicode has no character (letter subscripts, fractional powers), use inline math (`$h_w$`, `$F^{3/4}$`) or HTML `<sub>`/`<sup>`, whichever your output format renders.

## 4. Phase 3: final revision
- Formula sheet table (formula + units/notes) and a full **symbol legend**, grouped by topic, with a warning about letters that change meaning between topics.
- Rapid quiz (~25 Qs, answers below).
- Full mock paper in the exact format and mark split of the latest paper, with a marking scheme and computed answers.
- Sources list: every file and external link used.

## 5. Iterate from the user's questions
The user will ask about specific lines while studying (doc comments, `?? ` lines in the Markdown, or chat quotes).
- Question → a short, exam-oriented answer next to that line (and in the thread, if comments exist), with a source if you used one. Log it to `comments.json` as `{"anchor": "<exact text it refers to>", "q": "…", "a": "…"}`.
- Change request ("add the formula", "add a diagram", "this value is wrong") → edit in place and say what changed.
- "Check this figure" → cross-check slides vs textbook vs web sources, cite each, keep the professor's value in the notes and give the others beside it.
- Keep additions where the topic lives, not in a separate section.

## 6. PDF with the Q&A in page footers
- **Shell available:** run `python scripts/build_pdf.py study/ --comments study/comments.json -o notes.pdf` (see the script's header for requirements). It renders LaTeX with KaTeX, embeds diagrams, and prints each logged Q&A at the bottom of the page where its anchor text lands, with a `[Cn]` marker in the text.
- **Doc tool with export:** export to PDF, then add the Q&As as footnotes using the tool's footnote feature if it has one, or as an "Answers to your questions" appendix with page references.
- **Neither:** give the user the one-line build command plus the files, or tell them to print the Markdown from any editor that renders math (Typora, Obsidian, VS Code + Markdown PDF).
- Check one page with a formula, a diagram and a footer before calling it done.

## Rules of thumb
- Union, not intersection. Nothing from memory without a source you can cite.
- Never present a reconstructed or assumed answer as certain.
- Finish high-priority topics (asked in every paper) first and in full depth; low-priority topics get short notes.
- Keep chat replies short; the content goes in the notes.
