"""Pull the structure out of a text PDF into items.json for build.py.
Usage: python3 extract.py in.pdf items.json

Each item is [kind, data, page_index]; kind is h1/h2/h3, meta, p, ul, ol, code, table.
Classification is by the PDF's own fonts and indents (tuned on Claude Docs PDF exports):
  serif font -> heading (size picks the level), monospace -> LaTeX/code block,
  "Semibold"/"Bold" spans -> <b> (build.py renders them at normal weight anyway),
  lines at x~64 starting "1." -> numbered item, x~70-85 -> bullet, small text at x~60 -> byline.
Tables come from PyMuPDF find_tables(); a table split over pages with a repeated header is merged.
For PDFs laid out differently, inspect a page's spans first and adjust these thresholds.
"""
import pymupdf as fitz, html, re, json, sys

SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₙᵢⱼₖₘₚₛₜ₊₋", "0123456789aeoxnijkmpst+−"))
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹ᵀⁱⁿ⁺⁻", "0123456789Tin+−"))

def esc(t):
    out = []
    for ch in t:
        if ch in SUB:
            out.append(f"<sub>{SUB[ch]}</sub>")
        elif ch in SUP:
            out.append(f"<sup>{SUP[ch]}</sup>")
        else:
            out.append(html.escape(ch))
    s = "".join(out)
    return s.replace("</sub><sub>", "").replace("</sup><sup>", "")

d = fitz.open(sys.argv[1])
items = []  # flow of (kind, data)

def bold(span):
    return "Semib" in span["font"] or "Bold" in span["font"] or (span["flags"] & 16)

def runs_html(spans):
    h = ""
    for s in spans:
        t = esc(s["text"])
        h += f"<b>{t}</b>" if bold(s) else t
    return h.replace("</b><b>", "")

for pno, page in enumerate(d):
    tabs = page.find_tables().tables
    tboxes = [fitz.Rect(t.bbox) for t in tabs]
    elems = []  # (y, kind, payload)
    for t, r in zip(tabs, tboxes):
        rows = []
        for row in t.rows:
            cells = []
            for c in row.cells:
                if c is None:
                    cells.append("")
                    continue
                cr = fitz.Rect(c)
                spans = []
                lines = []
                for b in page.get_text("dict", clip=cr)["blocks"]:
                    for l in b.get("lines", []):
                        lr = fitz.Rect(l["bbox"])
                        if cr.contains(fitz.Point((lr.x0+lr.x1)/2, (lr.y0+lr.y1)/2)):
                            lines.append(runs_html(l["spans"]).strip())
                cells.append(" ".join(lines))
            rows.append(cells)
        elems.append((r.y0, "table", rows))
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            lr = fitz.Rect(l["bbox"])
            if any(tb.contains(fitz.Point((lr.x0+lr.x1)/2, (lr.y0+lr.y1)/2)) for tb in tboxes):
                continue
            sp = [s for s in l["spans"] if s["text"]]
            if not sp:
                continue
            if sp[0]["size"] < 7:  # page footer
                continue
            elems.append((lr.y0, "line", (lr, sp)))
    elems.sort(key=lambda e: e[0])
    prev_y = None
    for y, kind, payload in elems:
        if kind == "table":
            items.append(["table", payload, pno])
            prev_y = None
            continue
        lr, sp = payload
        f0 = sp[0]["font"]
        size = sp[0]["size"]
        text = "".join(s["text"] for s in sp)
        gap = (y - prev_y) if prev_y is not None else 99
        prev_y = y
        last = items[-1] if items else None
        if "Serif" in f0:
            lvl = 1 if size > 20 else 2 if size > 15 else 3
            if last and last[0] == f"h{lvl}" and gap < 32:
                last[1] += " " + esc(text.strip())
            else:
                items.append([f"h{lvl}", esc(text.strip()), pno])
            continue
        if "Mono" in f0:
            if last and last[0] == "code" and (gap < 20 or (gap == 99 and last[2] == pno - 1 and False)):
                sep = "" if last[1].endswith(" ") else " "
                last[1] += sep + text
            else:
                items.append(["code", text, pno])
            continue
        h = runs_html(sp)
        x = lr.x0
        if 60 <= x < 70 and re.match(r"^\d+\.\s", text):
            items.append(["ol", h, pno])
            continue
        if 70 <= x < 85:
            if last and last[0] in ("ol", "ul") and gap < 19.5:
                last[1] += " " + h
            else:
                items.append(["ul", h, pno])
            continue
        if 58 <= x < 70 and size < 11.5:  # meta line under title
            items.append(["meta", h, pno])
            continue
        # paragraph
        if last and last[0] == "p" and gap < 19.5:
            last[1] += " " + h
        elif last and last[0] == "p" and gap == 99 and last[2] == pno - 1 and not re.search(r"[.:?)✓]\s*(</b>)?$", last[1].strip()):
            last[1] += " " + h  # paragraph continuing across page break
        elif last and last[0] in ("ol", "ul") and gap == 99 and last[2] == pno - 1 and not re.search(r"[.:?)✓]\s*(</b>)?$", last[1].strip()):
            last[1] += " " + h
        else:
            items.append(["p", h, pno])

# merge tables split over pages (repeated header)
merged = []
for it in items:
    if it[0] == "table" and merged and merged[-1][0] == "table" and it[2] == merged[-1][2] + 1:
        prev = merged[-1][1]
        rows = it[1]
        if rows and rows[0] == prev[0]:
            rows = rows[1:]
        if rows and len(rows[0]) == len(prev[0]):
            prev.extend(rows)
            continue
    merged.append(it)

json.dump(merged, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
print(len(merged), "items")
from collections import Counter
print(Counter(i[0] for i in merged))
