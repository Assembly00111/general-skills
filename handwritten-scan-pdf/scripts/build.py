"""Build a handwritten-style HTML page from items.json (made by extract.py).
Usage: python3 build.py items.json out.html --assets DIR [--font kalam|gloria] [--skip-heading REGEX ...] [--keep-title]
"""
import json, re, html, argparse, os
ap = argparse.ArgumentParser()
ap.add_argument("items"); ap.add_argument("out")
ap.add_argument("--assets", required=True, help="folder where setup.sh installed fonts and KaTeX")
ap.add_argument("--font", default="kalam", choices=["kalam", "gloria"])
ap.add_argument("--skip-heading", action="append", default=[], help="regex; matching headings are dropped (case-insensitive)")
ap.add_argument("--keep-title", action="store_true")
args = ap.parse_args()
items = json.load(open(args.items))

# --- fixes ---
for it in items:
    if isinstance(it[1], str) and it[0] != "code":
        s = it[1].replace("ʲ", "<sup>j</sup>").replace("</sup><sup>", "")
        s = re.sub(r"\b([A-Za-z])_([A-Za-z]+)\b", r"\1<sub>\2</sub>", s)
        s = re.sub(r"(\w)- +(\w)", r"\1-\2", s)  # rejoin words hyphen-wrapped at line end
        s = re.sub(r"\s{2,}", " ", s)
        it[1] = s

# --- render ---
body = []
ul_open = ol_open = False
def close_lists():
    global ul_open, ol_open
    if ul_open: body.append("</ul>"); ul_open = False
    if ol_open: body.append("</ol>"); ol_open = False

for kind, data, pno in items:
    if kind != "ul" and ul_open: body.append("</ul>"); ul_open = False
    if kind != "ol" and ol_open: body.append("</ol>"); ol_open = False
    if kind in ("h1", "meta") and not args.keep_title:
        continue
    if kind in ("h1", "h2", "h3") and any(re.search(r, re.sub("<[^>]+>", "", data), re.I) for r in args.skip_heading):
        continue
    if kind in ("h1", "h2", "h3"):
        body.append(f"<{kind}>{data}</{kind}>")
    elif kind == "meta":
        body.append(f'<p class="meta">{data}</p>')
    elif kind == "p":
        cls = ' class="answer"' if data.startswith("<b>Answer") and not re.fullmatch(r"<b>Answer[^<]*:</b>", data.strip()) else ""
        body.append(f"<p{cls}>{data}</p>")
    elif kind == "ul":
        if not ul_open: body.append("<ul>"); ul_open = True
        body.append(f"<li>{data}</li>")
    elif kind == "ol":
        m = re.match(r"^(\d+)\.\s*(.*)$", data, re.S)
        n, txt = (m.group(1), m.group(2)) if m else ("", data)
        if not ol_open: body.append("<ol>"); ol_open = True
        body.append(f'<li value="{n}">{txt}</li>')
    elif kind == "code":
        body.append(f'<div class="eq" data-tex="{html.escape(data.strip(), quote=True)}"></div>')
    elif kind == "table":
        rows = data
        h = ['<table>']
        for ri, r in enumerate(rows):
            tag = "th" if ri == 0 else "td"
            h.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in r) + "</tr>")
        h.append("</table>")
        body.append("".join(h))
close_lists()

A = os.path.abspath(args.assets) + "/node_modules"
F = A + "/@fontsource/kalam/files"
G = A + "/@fontsource/gloria-hallelujah/files"
K = A + "/katex/dist"
if args.font == "kalam":
    FACE = f"@font-face {{ font-family: Hand; src: url({F}/kalam-latin-400-normal.woff2); }}"
    SIZE = "font-size: 12.5pt; line-height: 1.45"; SUBSZ = "72%"
else:
    FACE = f"@font-face {{ font-family: Hand; src: url({G}/gloria-hallelujah-latin-400-normal.woff2); }}"
    SIZE = "font-size: 12pt; line-height: 1.6"; SUBSZ = "80%"
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Handwritten notes</title>
<link rel="stylesheet" href="{K}/katex.min.css">
<script src="{K}/katex.min.js"></script>
<style>
{FACE}
@page {{ size: letter; margin: 0.75in 0.75in 0.8in 0.75in; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: Hand, KaTeX_Main, KaTeX_AMS, 'DejaVu Sans', cursive; {SIZE};
       color: #1f2430; margin: 0; }}
h1 {{ font-size: 22pt; line-height: 1.2; margin: 0 0 4pt; font-weight: 400; }}
h2 {{ font-size: 18pt; margin: 22pt 0 6pt; font-weight: 400;
      break-after: avoid; }}
h3 {{ font-size: 14.5pt; margin: 16pt 0 4pt; font-weight: 400; break-after: avoid; }}
.meta {{ color: #555; font-size: 11pt; margin: 0 0 14pt; }}
body > h2:first-child {{ margin-top: 0; }}
p {{ margin: 0 0 7pt; }}
b {{ font-weight: 400; }}
sub, sup {{ font-size: {SUBSZ}; line-height: 0; }}
ul, ol {{ margin: 0 0 8pt; padding-left: 24pt; }}
li {{ margin: 0 0 3pt; }}
.answer {{ margin: 4pt 0 9pt;
           break-inside: avoid; }}
.eq {{ margin: 6pt 0 10pt; padding: 2pt 0; overflow: visible; break-inside: avoid; }}
.eq .katex {{ font-size: 1.12em; }}
.eq.wrap {{ line-height: 2.6; }}
.eq .katex-display {{ margin: 0; text-align: left; }}
.eq .katex-display > .katex {{ text-align: left; }}
/* make the maths look hand-written too */
.katex .mathnormal, .katex .mord, .katex .mathrm, .katex .text, .katex .mbin, .katex .mrel, .katex .mop, .katex .mpunct {{
   font-family: Hand, KaTeX_Main, KaTeX_AMS; }}
.katex .mathnormal {{ font-style: normal; }}
table {{ border-collapse: collapse; margin: 6pt 0 12pt; font-size: 11.5pt; break-inside: avoid; }}
tr {{ break-inside: avoid; }}
th, td {{ border: none; padding: 1pt 12pt 1pt 0; text-align: left; vertical-align: top; }}
th {{ font-weight: 400; }}
</style></head><body>
{chr(10).join(body)}
<script>
document.querySelectorAll('.eq').forEach(el => {{
  try {{ katex.render(el.dataset.tex, el, {{displayMode: true, throwOnError: false}}); }}
  catch (e) {{ el.textContent = el.dataset.tex; }}
}});
document.fonts.ready.then(() => {{
  document.querySelectorAll('.eq').forEach(el => {{
    const k = el.querySelector('.katex'); if (!k) return;
    const w = k.scrollWidth, avail = el.clientWidth;
    if (w > avail) {{
      katex.render('\\displaystyle ' + el.dataset.tex, el, {{displayMode: false, throwOnError: false}});
      el.classList.add('wrap');
      el.querySelectorAll('.katex').forEach(kk => {{ if (kk.scrollWidth > avail) kk.style.fontSize = (1.12 * avail / kk.scrollWidth * 0.98) + 'em'; }});
    }}
  }});
  document.body.dataset.ready = '1';
}});
</script>
</body></html>"""
open(args.out, "w").write(doc)
print("ok", len(body))
