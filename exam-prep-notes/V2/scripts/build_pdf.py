#!/usr/bin/env python3
"""
build_pdf.py - turn exam-prep Markdown notes into a print-ready PDF, with the
student's Q&A printed in the footer of the page each question refers to.

Usage
    python build_pdf.py study/ -o notes.pdf
    python build_pdf.py study/ --comments study/comments.json -o notes.pdf

Input
    study/            folder of Markdown files, combined in filename order
                      (00_plan.md, 01_module.md, ... 99_revision.md).
                      Math: $inline$, $$display$$ or ```latex blocks.
                      Diagrams: ![caption](diagrams/x.svg) or ```mermaid blocks.
    comments.json     optional list of {"anchor": "exact text in the notes",
                                         "q": "question", "a": "answer"}

Requirements
    pip install markdown pypdf reportlab pdfplumber
    Google Chrome or Chromium installed (used headless to print).
    Internet access while building (KaTeX and Mermaid load from a CDN).
"""
import argparse, glob, html, io, json, os, re, shutil, subprocess, sys, tempfile

import markdown

KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"

CSS = """
@page{size:A4;margin:16mm 15mm 18mm 15mm}
body{font-family:"DejaVu Sans",Arial,sans-serif;font-size:10.5pt;line-height:1.42;color:#111}
h1{font-size:20pt}h2{font-size:15pt;margin-top:18pt;border-bottom:1px solid #ccc;padding-bottom:3pt}
h3{font-size:12.5pt;margin-top:12pt}
table{border-collapse:collapse;width:100%;font-size:9pt;margin:6pt 0}
td,th{border:1px solid #bbb;padding:3pt 5pt;vertical-align:top}th{background:#f0efec}
blockquote{border-left:3px solid #7aa7e0;background:#f3f7fd;margin:6pt 0;padding:4pt 8pt;font-size:9.5pt}
pre{background:#f5f5f5;padding:6pt;font-size:8.5pt;white-space:pre-wrap}
img{max-width:100%}p>img:only-child{display:block;margin:8pt auto;page-break-inside:avoid}
.math-display{margin:4pt 0;page-break-inside:avoid}
sup.fn{color:#c0392b;font-weight:bold;font-size:7.5pt}
"""


def find_chrome(explicit):
    if explicit:
        return explicit
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"):
        p = shutil.which(name)
        if p:
            return p
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if os.path.exists(p):
            return p
    sys.exit("Chrome/Chromium not found; pass --chrome PATH")


def protect_math(md):
    """Pull math out before Markdown runs, so _ and ^ inside it are not mangled."""
    store = []

    def keep(tex, display):
        store.append((tex, display))
        return f"@@MATH{len(store) - 1}@@"

    md = re.sub(r"```latex\s*\n(.*?)```", lambda m: "\n\n" + keep(m.group(1).strip(), True) + "\n\n", md, flags=re.S)
    md = re.sub(r"\$\$(.+?)\$\$", lambda m: keep(m.group(1).strip(), True), md, flags=re.S)
    md = re.sub(r"(?<![\\$])\$(?!\s)([^$\n]+?)(?<!\s)\$", lambda m: keep(m.group(1), False), md)
    md = re.sub(r"```mermaid\s*\n(.*?)```", lambda m: '\n<pre class="mermaid">' + html.escape(m.group(1)) + "</pre>\n", md, flags=re.S)
    return md, store


def katex_offline(store):
    """Render math with Node + KaTeX if available (npm install katex); else None."""
    node = shutil.which("node")
    if not node or not store:
        return None
    js = ("const k=require('katex');const a=JSON.parse(require('fs').readFileSync(0,'utf8'));"
          "process.stdout.write(JSON.stringify(a.map(([t,d])=>k.renderToString(t,{displayMode:d,throwOnError:false}))));")
    try:
        r = subprocess.run([node, "-e", js], input=json.dumps(store), capture_output=True, text=True, check=True)
        out = json.loads(r.stdout)
        css = subprocess.run([node, "-e", "process.stdout.write(require.resolve('katex/dist/katex.min.css'))"],
                             capture_output=True, text=True, check=True).stdout
        return out, css
    except Exception:
        return None


def restore_math(h, store, rendered=None):
    def put(m):
        i = int(m.group(1))
        tex, display = store[i]
        if rendered:
            return f'<div class="math-display">{rendered[i]}</div>' if display else rendered[i]
        t = html.escape(tex)
        return f'<div class="math-display">\\[{t}\\]</div>' if display else f"\\({t}\\)"
    h = re.sub(r"<p>@@MATH(\d+)@@</p>", put, h)
    return re.sub(r"@@MATH(\d+)@@", put, h)


def add_markers(h, comments):
    placed = {}
    for i, c in enumerate(comments, 1):
        key = html.escape(c["anchor"], quote=False)
        pos = h.find(key)
        if pos < 0:
            print(f"warning: anchor not found for comment {i}: {c['anchor'][:60]!r}", file=sys.stderr)
            continue
        end = pos + len(key)
        h = h[:end] + f'<sup class="fn">[C{i}]</sup>' + h[end:]
        placed[i] = c
    return h, placed


def build_html(folder, comments):
    files = sorted(glob.glob(os.path.join(folder, "*.md")))
    if not files:
        sys.exit(f"no .md files in {folder}")
    md = "\n\n".join(open(f, encoding="utf-8").read() for f in files)
    md, store = protect_math(md)
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "md_in_html", "sane_lists"])
    off = katex_offline(store)
    body = restore_math(body, store, off[0] if off else None)
    body, placed = add_markers(body, comments)
    css_link = ("file://" + os.path.abspath(off[1])) if off else f"{KATEX}/katex.min.css"
    head = f"""<meta charset="utf-8"><style>{CSS}</style>
<link rel="stylesheet" href="{css_link}">
<script src="{KATEX}/katex.min.js"></script>
<script src="{KATEX}/contrib/auto-render.min.js"></script>
<script src="{MERMAID}"></script>
<script>
document.addEventListener('DOMContentLoaded', function () {{
  if (window.renderMathInElement) renderMathInElement(document.body, {{delimiters: [
    {{left: '\\\\[', right: '\\\\]', display: true}},
    {{left: '\\\\(', right: '\\\\)', display: false}}], throwOnError: false}});
  if (window.mermaid) mermaid.initialize({{startOnLoad: true}});
}});
</script>"""
    return f"<!doctype html><html><head>{head}</head><body>{body}</body></html>", placed


def print_pdf(chrome, html_path, pdf_path):
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", "--virtual-time-budget=15000",
                    f"--print-to-pdf={pdf_path}", "file://" + os.path.abspath(html_path)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def add_footers(src, dst, placed):
    import pdfplumber
    from pypdf import PdfReader, PdfWriter, Transformation
    from reportlab.pdfgen import canvas
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import Paragraph
    from xml.sax.saxutils import escape

    pages = {}
    with pdfplumber.open(src) as pdf:
        for i, p in enumerate(pdf.pages):
            for m in re.findall(r"\[C(\d+)\]", p.extract_text() or ""):
                pages.setdefault(int(m), i)
    bypage = {}
    for k, i in pages.items():
        bypage.setdefault(i, []).append(k)

    st = ParagraphStyle("n", fontName="Helvetica", fontSize=7.2, leading=8.9, spaceAfter=3)
    r, w = PdfReader(src), PdfWriter()
    for i, pg in enumerate(r.pages):
        if i in bypage:
            W, H = float(pg.mediabox.width), float(pg.mediabox.height)
            paras = [Paragraph(f'<font name="Helvetica-Bold" color="#c0392b">[C{k}]</font> '
                               f'<font name="Helvetica-Bold">Q: {escape(placed[k]["q"])}</font> '
                               f'A: {escape(placed[k]["a"])}', st) for k in sorted(bypage[i])]
            fw = W - 84
            hsum = sum(p.wrap(fw, 10000)[1] + 3 for p in paras) + 16
            s = (H - hsum - 10) / H
            pg.add_transformation(Transformation().scale(s, s).translate((W - W * s) / 2, hsum + 4))
            buf = io.BytesIO()
            c = canvas.Canvas(buf, pagesize=(W, H))
            c.setStrokeColorRGB(.75, .75, .75)
            c.line(42, hsum + 2, W - 42, hsum + 2)
            c.setFont("Helvetica-Bold", 7)
            c.setFillColorRGB(.4, .4, .4)
            c.drawString(42, hsum - 8, "Answers to your questions on this page")
            y = hsum - 14
            for p in paras:
                _, ph = p.wrap(fw, 10000)
                p.drawOn(c, 42, y - ph)
                y -= ph + 3
            c.save()
            buf.seek(0)
            pg.merge_page(PdfReader(buf).pages[0])
        w.add_page(pg)
    w.write(dst)
    missing = set(placed) - set(pages)
    if missing:
        print(f"warning: markers not found in PDF for comments {sorted(missing)}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("-o", "--out", default="notes.pdf")
    ap.add_argument("--comments", help="comments.json with anchor/q/a entries")
    ap.add_argument("--chrome", help="path to Chrome/Chromium")
    ap.add_argument("--keep-html", action="store_true")
    a = ap.parse_args()

    comments = json.load(open(a.comments, encoding="utf-8")) if a.comments else []
    page, placed = build_html(a.folder, comments)
    html_path = os.path.join(a.folder, "_print.html")  # beside the notes so relative image paths work
    open(html_path, "w", encoding="utf-8").write(page)
    chrome = find_chrome(a.chrome)
    with tempfile.TemporaryDirectory() as tmp:
        raw = os.path.join(tmp, "raw.pdf")
        print_pdf(chrome, html_path, raw)
        if placed:
            add_footers(raw, a.out, placed)
        else:
            shutil.copy(raw, a.out)
    if not a.keep_html:
        os.remove(html_path)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
