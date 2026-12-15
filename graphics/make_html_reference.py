#!/usr/bin/env python3
# Convert the paged-PDF reference HTML into a single self-contained SCREEN/scroll
# web document: centered column + real margins, clickable TOC, embedded screenshots,
# and a @media print block so Edge's Save-as-PDF comes out clean.
import re, base64, pathlib, html as _html

SRC = pathlib.Path("/home/claude/windows10_refurbishing/graphics/win10_technical_reference.html")
IMGDIR = SRC.parent / "ref_img"
OUT = pathlib.Path("/home/claude/windows10_refurbishing/graphics/Win10_System_Technical_Reference.html")

doc = SRC.read_text(encoding="utf-8")

# ---------- 1. inline every ref_img screenshot as a data URI ----------
inlined = [0]
def _inline(m):
    pre, path, post = m.group(1), m.group(2), m.group(3)
    f = SRC.parent / path                     # resolve relative to the graphics dir (ref_img/ or root)
    if not f.exists():
        return m.group(0)
    ext = f.suffix.lower().lstrip('.')
    mime = 'image/jpeg' if ext in ('jpg', 'jpeg') else f'image/{ext}'
    b64 = base64.b64encode(f.read_bytes()).decode()
    inlined[0] += 1
    return f'{pre}data:{mime};base64,{b64}{post}'
# inline every LOCAL image — ref_img screenshots AND the root system diagram — picking MIME by extension
doc = re.sub(r'(<img[^>]*\bsrc=")((?:ref_img/)?[^"]+\.(?:png|jpg|jpeg|gif|webp|svg))("[^>]*>)', _inline, doc)

# ---------- 2. slug helper + id injection on headings ----------
def slug(code):
    code = code.replace('&nbsp;', ' ').replace('§', 's')
    return re.sub(r'[^a-z0-9]', '', code.lower())

def tslug(text):
    text = re.sub(r'<[^>]+>', '', text)
    text = _html.unescape(text).replace('&nbsp;', ' ')
    text = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
    return text[:40]

code2id, text2id = {}, {}

# h3 with an sn/code span -> id from the code
def _h3(m):
    attrs, code, rest = m.group(1), m.group(2), m.group(3)
    sid = slug(code)
    code2id[code.strip()] = sid
    text2id[tslug(rest)] = sid
    return f'<h3 id="{sid}"{attrs}><span class="sn">{code}</span>{rest}</h3>'
doc = re.sub(r'<h3([^>]*)><span class="sn">([^<]*)</span>(.*?)</h3>', _h3, doc)

# part-title h2 (no sn) -> id from its text
def _h2(m):
    attrs, text = m.group(1), m.group(2)
    sid = tslug(text)
    text2id[tslug(text)] = sid
    return f'<h2 id="{sid}"{attrs}>{text}</h2>'
doc = re.sub(r'<h2([^>]*class="part-title"[^>]*)>(.*?)</h2>', _h2, doc)

# divider h1 -> id from its text (strip the inner <span class="g">)
def _h1(m):
    attrs, inner = m.group(1), m.group(2)
    sid = tslug(inner)
    text2id[tslug(inner)] = sid
    return f'<h1 id="{sid}"{attrs}>{inner}</h1>'
doc = re.sub(r'<h1([^>]*)>(.*?)</h1>', _h1, doc, flags=re.S)

# ---------- 3. clickable TOC rows ----------
SPECIAL = {'§0': 'how-to-read-this', 'A': 'the-fork'}  # coded rows whose target is a part-title
def _row(m):
    code = m.group(1).strip()
    body = m.group(2)
    target = None
    if code:
        target = code2id.get(code) or SPECIAL.get(code) or text2id.get(tslug(body))
    else:  # empty code -> match by visible text (Build order / The whole system...)
        target = text2id.get(tslug(body))
    inner = f'<span class="c">{m.group(1)}</span><span>{body}</span>'
    if target:
        return f'<div class="row"><a href="#{target}">{inner}</a></div>'
    return f'<div class="row">{inner}</div>'
toc_links = [0]
def _row_count(m):
    toc_links[0] += 1
    return _row(m)
doc = re.sub(r'<div class="row"><span class="c">([^<]*)</span><span>(.*?)</span></div>', _row_count, doc, flags=re.S)

# ---------- 4. screen + print CSS (appended so it overrides the paged rules) ----------
SCREEN_CSS = r"""
  /* ===== screen layout: centered document column with real margins ===== */
  html{ background:#e7ebf1; scroll-behavior:smooth; }
  body{ max-width:900px; margin:28px auto 70px; padding:60px 68px 96px;
        background:#fff; border:1px solid #d3d9e2;
        box-shadow:0 1px 2px rgba(20,40,70,.05), 0 24px 60px rgba(20,40,70,.12); }
  .cover{ padding-top:14px !important; }
  .divider{ padding-top:46px !important; }
  .blankpage .msg{ margin-top:40px !important; }
  :target{ scroll-margin-top:16px; }
  .toc a{ display:flex; gap:8px; text-decoration:none; color:inherit; border-radius:3px; }
  .toc a:hover{ color:var(--gold); background:#f3f6fb; }
  .toc a:hover .c{ color:var(--gold); }
  img.shot{ max-height:none; }                 /* no print-height cap on screen */
  a{ color:var(--navy2); }
  .backtop{ position:fixed; right:18px; bottom:18px; z-index:50; display:none;
            width:40px; height:40px; border-radius:50%; background:var(--navy); color:#fff;
            font:700 18px/40px var(--disp); text-align:center; text-decoration:none;
            box-shadow:0 4px 14px rgba(20,40,70,.3); }
  @media(max-width:620px){ body{ padding:30px 18px 70px; margin:0 auto; border:0; box-shadow:none; }
     .toc{ columns:1; } }

  /* ===== print: let Edge/any browser make a clean paginated PDF ===== */
  @media print{
    @page{ size:Letter; margin:0.7in 0.72in; }
    html{ background:#fff; }
    body{ max-width:none; margin:0; padding:0; border:0; box-shadow:none; }
    .backtop{ display:none !important; }
    .part, .divider, h3.pgtop, .notes, .blankpage{ break-before:page; }
    .cover{ padding-top:120px !important; }
    .divider{ padding-top:180px !important; }
    p, li, .box, .law, .needshot, figure, table, tr{ break-inside:avoid; }
    h2.part-title, h3{ break-after:avoid; }
    a{ color:inherit; text-decoration:none; }
  }
"""
doc = doc.replace('</style>', SCREEN_CSS + '\n</style>', 1)

# back-to-top button + tiny reveal script, before </body>
BACKTOP = ('\n<a href="#" class="backtop" id="backtop" aria-label="Back to top">↑</a>\n'
           '<script>(function(){var b=document.getElementById("backtop");'
           'addEventListener("scroll",function(){b.style.display=scrollY>600?"block":"none";});'
           'b.addEventListener("click",function(e){e.preventDefault();scrollTo({top:0,behavior:"smooth"});});})();</script>\n')
doc = doc.replace('</body>', BACKTOP + '</body>', 1)

OUT.write_text(doc, encoding="utf-8")
print(f"images inlined: {inlined[0]}  | TOC rows: {toc_links[0]} (linked where a target exists)")
print(f"heading ids: {len(set(list(code2id.values())+list(text2id.values())))}")
print(f"wrote {OUT}  ({OUT.stat().st_size:,} bytes)")
