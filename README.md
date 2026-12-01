# exam-prep-notes

A Claude skill that turns a folder of course material into a complete, exam-ready study pack. Give it the course handout, past papers, lecture slides and textbooks, and it builds a structured study doc and a printable PDF covering everything the exam can ask.

## What it does

1. **Reads all your files.** That includes scanned textbooks and image-only slides (it uses OCR). It checks the exam date and format against the handout and lists any reference books missing from your folder.
2. **Maps the syllabus.** You get a table of every topic: which source covers it (book, chapter, page or slide), how often it appeared in past papers, the question type and a priority. It also analyses question patterns (repeats, mark splits, likely surprises) and makes an hour-by-hour study plan up to the exam. Then it waits for your go-ahead.
3. **Writes chapter-by-chapter notes** in a living doc you can read while it's still being written. Each chapter has:
   - theory merged from **all** sources (their union, not their intersection), including every point from your professor's slides
   - every formula typeset, with a symbol legend directly underneath, and full derivations where papers ask for them
   - **every past-paper question quoted word for word** above its model answer
   - worked solutions to every past-paper numerical, with each number re-checked in code
   - labelled diagrams of every set-up or mechanism you'd be expected to draw
   - quality parameters, likely questions and common traps
   - end-of-chapter practice problems from your textbooks, with solutions
4. **Cites everything.** If a topic isn't in your files, it finds a freely accessible source (NPTEL/IIT notes, university course notes, open textbooks, open-access papers), writes from it and links it. It never fills gaps from memory. Anything it had to assume is marked "check against your tutorial key".
5. **Builds a final revision pack:** formula sheet, full symbol legend, a 25-question rapid quiz, and a mock paper in your exam's exact format with a marking scheme.
6. **Handles your comments.** Comment on any line of the doc while studying ("explain this", "add the formula", "check this value against the textbook", "add a diagram") and it answers in the thread or edits the doc.
7. **Produces a PDF** with typeset formulas and diagrams. Your comment answers are printed as footnotes at the bottom of the page each one refers to.

## How to use

1. Add this skill to Claude (save `SKILL.md` as a skill).
2. Connect or upload a folder with your course material, ideally:
   - the course handout (syllabus, textbook mapping, exam format)
   - past papers (midsems and compres)
   - lecture slides, from any year or college
   - textbooks (PDFs)
3. Say something like: *"Use exam-prep-notes for my ME F415 Gas Dynamics compre on 10 Dec, 9 AM."*
4. Review the syllabus map and say **go**.
5. Start reading as soon as the first chapter appears. Comment on anything unclear.
6. Ask for the PDF when you're done.

## Notes and limits

- If sources disagree, your current professor's material wins. Other values are shown beside it with their source.
- Older slides are treated as a guide to emphasis, not proof of this year's syllabus. The handout defines the syllabus.
- Answers to ambiguous past-paper questions are labelled as reconstructions, so check them against official solutions when you can.
- The doc, diagrams and comment workflow rely on Claude's Docs tools. The PDF step uses KaTeX, headless Chrome, pypdf and reportlab inside Claude's workspace.

## Files

- `SKILL.md`: the skill instructions Claude follows.
- `README.md`: this file.
