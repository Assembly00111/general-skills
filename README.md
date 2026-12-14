# General Skills

<<<<<<< HEAD
This repository contains AI skills for study and documents. Each skill has its own README with setup and usage instructions.

## Skills

### exam-prep-notes

Turns course materials (handout, past papers, slides, textbooks) into structured exam-preparation notes and a revision pack.

- [V2](exam-prep-notes/V2/README.md) is the platform-independent version. It includes a script for building a PDF from Markdown notes.
- [V1](exam-prep-notes/V1/README.md) is the original Claude-focused version.

### handwritten-scan-pdf

Rewrites a typed PDF in a handwritten font (Kalam or Gloria Hallelujah) and can also make it look scanned. It removes bold, titles, headers, lines and table borders, renders the maths properly, and keeps all the content.

- [README](handwritten-scan-pdf/README.md): what it does, how to add it to Claude, and how to use it.

## Adding a skill to Claude

1. Zip the skill's folder, e.g. `handwritten-scan-pdf/`, so the folder itself is at the top of the zip.
2. In Claude, go to **Customize > Skills**, click **+**, then **+ Create skill > Upload a skill**, and upload the zip.
3. Code execution must be on (**Settings > Capabilities**).
=======
This repository contains the `exam-prep-notes` skill, which helps turn course
materials into structured exam-preparation notes and a revision pack.

## Versions

- [V2](exam-prep-notes/V2/README.md) is the platform-independent version and
  includes a script for building a PDF from Markdown notes.
- [V1](exam-prep-notes/V1/README.md) is the original Claude-focused version.

See each version's README for setup and usage instructions.
>>>>>>> 9ca9e9609b6e66a62316d37411f4cc615f792044
