# exam-prep-notes

An AI skill that turns a folder of course material into a complete, exam-ready study pack. Give it the course handout, past papers, lecture slides and textbooks. It builds structured study notes and a printable PDF covering everything the exam can ask.

It works with **any capable AI assistant or coding agent**: Claude, ChatGPT, Gemini, Cursor, GitHub Copilot, Codex, Windsurf or local models. It checks which tools the assistant has and adapts. With richer tools you get richer output (live doc, inline comments, drawn diagrams, auto-built PDF). With fewer tools it falls back to Markdown files and chat.

## What it does

1. **Reads all your files.** That includes scanned textbooks and image-only slides (OCR, if the agent can run code). It checks the exam date and format against the handout and lists any reference books that are missing.
2. **Maps the syllabus.** A table of every topic: where it's covered (book, chapter, page or slide), how often it appeared in past papers, question type and priority. It also analyses question patterns and makes an hour-by-hour study plan. Then it waits for your go-ahead.
3. **Writes chapter-by-chapter notes**, highest priority first:
   - theory merged from **all** sources (their union, not their intersection), including every point from your professor's slides
   - every formula typeset, with a symbol legend directly underneath, and derivations where papers ask for them
   - **every past-paper question quoted word for word** above its model answer
   - worked solutions to every past-paper numerical, with numbers re-checked in code when the agent can run it
   - labelled diagrams of every set-up or mechanism you'd be expected to draw
   - quality parameters, likely questions and common traps
   - end-of-chapter practice problems from your textbooks, with solutions
   - proper subscripts and superscripts throughout (H₂O, 10⁻⁶, h<sub>w</sub>), not `h_w` or `10^-6`
4. **Cites everything.** If a topic isn't in your files, it finds a freely accessible source (NPTEL/IIT notes, university course notes, open textbooks, open-access papers), writes from it and links it. It never fills gaps from memory. Assumed answers are marked "check against your tutorial key".
5. **Builds a final revision pack:** formula sheet, full symbol legend, a 25-question rapid quiz, and a mock paper in your exam's format with a marking scheme.
6. **Answers your questions on specific lines** (doc comments, `?? ` lines in the Markdown, or quotes in chat) and edits the notes when you ask.
7. **Produces a PDF** with typeset formulas and diagrams, with your Q&As printed at the foot of the page each one refers to.

## Setup by platform

| Platform | How to install | Best mode |
| --- | --- | --- |
| **Claude** (claude.ai / desktop) | Save `SKILL.md` as a skill. Connect your course folder or upload the files | Full: live doc, inline comments, drawn diagrams, automatic PDF |
| **Claude Code / Codex / Cursor / Windsurf / Copilot agent** | Copy this folder into your project (e.g. `.claude/skills/exam-prep-notes/`), or paste the body of `SKILL.md` into `AGENTS.md` / `.cursorrules` / your rules file. Put the course files in the repo | Full file mode: Markdown notes in `study/`, code-checked numbers, PDF via `scripts/build_pdf.py` |
| **ChatGPT** (custom GPT or Project) | Paste the body of `SKILL.md` (everything below the `---` header) into the GPT's Instructions or the Project instructions. Upload the course files as knowledge or attachments | Works well with code interpreter and web search on. Notes arrive as chapter messages or downloadable Markdown |
| **Gemini** (Gem or AI Studio system prompt) | Paste the body of `SKILL.md` into the Gem instructions. Attach the files | Chat mode: chapter by chapter; build the PDF locally |
| **Any other chat model** | Paste the body of `SKILL.md` as the first message or system prompt, then upload the files | Chat mode |

Tip: turn on file upload, code execution and web search wherever the platform offers them. Each one unlocks a part of the workflow (OCR and verified numbers, cited sources for gaps).

## How to use (for the best output)

1. **Start 3–4 days early if you can.** It can work overnight, but more time leaves room for textbook practice, sourced gap-filling and comment rounds.
2. **Put everything in one folder** with clear names:

   ```
   course/
     Handout.pdf
     Exams/Compre_2023-24.pdf, Midsem_2025-26.pdf, ...
     Slides/2025-26/..., Slides/2022-23/...
     Textbooks/...
     Solutions/Tutorial_3.pdf        (lets it check ambiguous answers)
     MyNotes/...                     (phone photos are fine)
   ```

3. **Start with one message containing what the files can't say:**
   > Use exam-prep-notes for ME F415 Gas Dynamics. Final exam 10 Dec, 9 AM, closed book, 180 min. Chapters 1–6 were taught; chapter 7 was skipped. Tutorial solutions are in Solutions/.
4. **Check the syllabus map before saying "go".** Fix priorities and skipped topics now, while it's cheap.
5. **Read as chapters arrive**, highest priority first.
6. **Ask about specific lines.** Comment on the line in a doc, write `?? your question` under it in the Markdown, or quote it in chat. Requests that work well: "explain in short", "derive this", "add the formula/diagram", "check this value against the slides", "solve textbook Ex 6.10", "give me 3 more numericals like this".
7. **Sit the mock paper timed**, then ask about whatever you got wrong.
8. **Build the PDF last**, so all your Q&As end up in the footers.
9. After the exam, tell it what actually came up. Next time, mention that and the syllabus map will predict much better.

## Building the PDF yourself

The agent runs this automatically when it can. You can also run it yourself:

```bash
pip install -r scripts/requirements.txt
npm install katex                     # optional: render math offline
python scripts/build_pdf.py study/ --comments study/comments.json -o notes.pdf
```

- `study/` holds the Markdown notes, combined in filename order. Math goes in `$…$`, `$$…$$` or ```` ```latex ```` blocks. Diagrams are images (`![](diagrams/x.svg)`) or ```` ```mermaid ```` blocks.
- `comments.json` is a list of `{"anchor": "exact text in the notes", "q": "...", "a": "..."}`. Each one gets a red `[Cn]` marker in the text and a footer on that page.
- Needs Google Chrome or Chromium. Mermaid diagrams (and math, if KaTeX isn't installed through npm) need internet while building.

## Notes and limits

- If sources disagree, your current professor's material wins. Other values are shown beside it with their source.
- Older slides are treated as a guide to emphasis, not proof of this year's syllabus. The handout defines the syllabus.
- Output quality depends on the model and its tools. Chat-only models without code or web can't verify numbers or fetch sources, and the skill says so.
- Answers to ambiguous past-paper questions are labelled as reconstructions, so check them against official solutions when you can.

## Files

```
exam-prep-notes/
  SKILL.md                  the instructions the AI follows (platform-neutral)
  README.md                 this file
  scripts/build_pdf.py      Markdown notes + Q&A -> PDF with page-footer answers
  scripts/requirements.txt  Python dependencies for the build script
```
