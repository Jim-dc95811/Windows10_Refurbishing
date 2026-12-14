#!/usr/bin/env python3
"""House-style Markdown -> PDF renderer for the Windows10_Refurbishing guides.
Usage: python3 md_to_pdf.py <input.md> <output.pdf> "<Title>"
One coherent pipeline: python-markdown -> house CSS -> Playwright page.pdf (Letter).
Human-style layout: each top-level (##) subject starts fresh on a page; headings
never orphan; paragraphs/lists/code/tables never split across a page break.
"""
import sys, re, pathlib, markdown
from playwright.sync_api import sync_playwright

md_path, out_path, title = sys.argv[1], sys.argv[2], sys.argv[3]
text = pathlib.Path(md_path).read_text(encoding="utf-8")
body = markdown.markdown(text, extensions=["extra", "sane_lists"])

# Wrap each ##-section so subjects stay whole and start on a fresh page.
chunks = re.split(r"(?=<h2)", body)
parts = []
if chunks[0].strip():
    parts.append('<section class="lead">' + chunks[0] + "</section>")
for i, ch in enumerate(chunks[1:]):
    cls = "subj first" if i == 0 else "subj"
    parts.append(f'<section class="{cls}">' + ch + "</section>")
content = "\n".join(parts)

CSS = """
:root{ --fg:#1b2230; --muted:#5a6680; --faint:#8893a8; --accent:#1f7a46;
  --accent-ink:#0c3f22; --line:#c3ccde; --zone:#eef1f6; --ink2:#2b3a57; }
*{ box-sizing:border-box; }
body{ margin:0; color:var(--fg); background:#fff;
  font:11.5pt/1.55 "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  -webkit-print-color-adjust:exact; print-color-adjust:exact; }
h1{ font:600 24pt/1.15 "Space Grotesk","Inter",sans-serif; color:var(--accent-ink);
  margin:0 0 6pt; letter-spacing:-.01em; }
h2{ font:600 15pt/1.2 "Space Grotesk","Inter",sans-serif; color:var(--accent-ink);
  margin:0 0 9pt; padding-bottom:4pt; border-bottom:2px solid var(--accent); }
h3{ font:600 12pt/1.25 "Inter",sans-serif; color:var(--ink2); margin:14pt 0 4pt; }
p{ margin:6pt 0; }
ul,ol{ margin:6pt 0; padding-left:20pt; } li{ margin:3pt 0; }
a{ color:var(--accent-ink); text-decoration:underline; }
code{ font:10pt/1.4 "SFMono-Regular",ui-monospace,Menlo,Consolas,monospace;
  background:var(--zone); border:1px solid var(--line); border-radius:4px;
  padding:0.5pt 4pt; color:var(--ink2); }
pre{ background:var(--zone); border:1px solid var(--line); border-left:4px solid var(--accent);
  border-radius:8px; padding:10pt 12pt; overflow:auto; }
pre code{ background:none; border:none; padding:0; }
blockquote{ margin:10pt 0; padding:8pt 14pt; background:#fbfbe9; border:1px solid #e4e4b0;
  border-left:4px solid var(--accent); border-radius:8px; color:var(--ink2); }
blockquote p{ margin:3pt 0; }
hr{ border:none; border-top:1px solid var(--line); margin:14pt 0; }
img{ max-width:100%; height:auto; display:block; margin:10pt auto; border:1px solid var(--line); border-radius:6px; }
table{ border-collapse:collapse; margin:8pt 0; width:100%; }
th,td{ border:1px solid var(--line); padding:5pt 8pt; text-align:left; font-size:10.5pt; }
th{ background:var(--zone); }
section.subj{ break-before:page; }
section.subj.first{ break-before:avoid; }
h1,h2,h3{ break-after:avoid; }
p,li,pre,blockquote,table,img{ break-inside:avoid; }
@page{ size:Letter; margin:0.8in 0.8in 0.9in 0.8in; }
"""

full = f"""<!doctype html><html><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head><body><main>{content}</main></body></html>"""

# Write the temp HTML in the Markdown's own directory so relative asset paths
# (e.g. images/foo.png) resolve exactly as the source intends.
md_dir = pathlib.Path(md_path).resolve().parent
html_tmp = md_dir / "_mdpdf_tmp.html"
html_tmp.write_text(full, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(html_tmp.as_uri(), wait_until="networkidle")
    pg.pdf(path=out_path, prefer_css_page_size=True, print_background=True)
    b.close()
html_tmp.unlink(missing_ok=True)
print("rendered:", out_path)
