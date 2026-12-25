"""Build from chapters only. Requires Noto Sans CJK SC, Python 3.12,
WeasyPrint==70.0, Markdown==3.11.5, qrcode==8.3.1 and PyYAML. Run python scripts/build_pdf.py.
"""
from pathlib import Path
from html import escape
import re

import qrcode
import markdown
import yaml
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "downloads" / "beyond-reading-science-zh-CN.pdf"
SITE = "https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/"
CSS = """
@page {
 size:166mm 236mm; margin:20mm 20mm 19mm;
 font:8pt "Noto Sans CJK SC";color:#40625f;
 @top-left {content:"超越阅读科学"}
 @top-right {content:string(chapter)}
 @bottom-left {content:"NATALIE WEXLER";letter-spacing:1pt;font-size:7pt}
 @bottom-center {content:"shepherdwyq.github.io/Beyond-the-Science-of-Reading";font-size:7.5pt}
 @bottom-right {content:counter(page)}
}
@page:first {
 margin:0; background:#134e48;
 @top-left {content:none} @top-right {content:none}
 @bottom-center {content:none} @bottom-left {content:none} @bottom-right {content:none}
}
body {margin:0;color:#142f2c;font:11pt/1.78 "Noto Sans CJK SC";overflow-wrap:anywhere}
.cover {padding:22mm 18mm 0;color:#fff1ce}
.cover b {font-size:36pt;display:block;margin:10mm 0 0}
.cover div {font-size:16pt}
.cover > svg {width:100%;margin:8mm 0}
.cover a {color:#fff1ce}
.cover footer svg {float:right;width:26mm;height:26mm}
.cover footer span {font-size:10pt;line-height:2.5}
.cover footer {border-top:.5pt solid #61938c;padding-top:5mm;font-size:9pt}
section,nav {break-before:page}
h1 {font-size:22pt;line-height:1.35;color:#134e48;margin:3mm 0}
h2,h3,h4 {color:#135954;font-size:14pt;line-height:1.45;margin:6mm 0 3mm}
h3,h4 {font-size:12pt}
header, h2,h3,h4 {break-after:avoid}
header {margin-bottom:6mm;border-bottom:.5pt solid #a2c1bc;padding-bottom:5mm}
header b,nav b {color:#a44824}
header b {string-set:chapter attr(data-name)}
header div {color:#40625f;font-size:10pt;line-height:1.4}
p {margin:0 0 3mm;widows:2;orphans:2}
hr {border:none;border-top:.5pt solid #a2c1bc;margin:4mm 0}
a {color:#12635c;text-decoration:none}
nav a {display:block;line-height:1.9;font-size:10pt;border-bottom:.3pt solid #dce9e5}
nav a:after {content:target-counter(attr(href),page);float:right;color:#a44824}
nav b {display:inline-block;width:12mm}
nav p {margin-top:5mm;font-size:9pt;color:#40625f}
blockquote {margin:4mm 0;padding:2mm 4mm;border-left:2pt solid #ed9a64;background:#f6f8f6}
blockquote p:last-child {margin:0}
.folio {float:left;margin-left:-11mm;width:9mm;text-align:right;color:#587975;font-size:7pt}
.folio:before {content:attr(data-page)}
ul,ol {padding-left:6mm} li {margin-bottom:2mm}
.index ul {margin:0} .index li {margin:0;line-height:1.55}
.index,.references {font-size:9.5pt}
.references p {break-inside:avoid;line-height:1.5}
.references span {display:block}
.references strong {color:#134e48}
table {border-collapse:collapse;width:100%;font-size:9pt}
td,th {padding:2mm;border:.5pt solid #95b5aa}
th {background:#e0efe9}
"""


def build():
    chapters = {}
    for path in (ROOT / "chapters").glob("*.md"):
        if path.name == "README.md":
            continue
        _, head, body = path.read_text(encoding="utf-8").split("---", 2)
        meta = yaml.safe_load(head)
        key = meta["order"]
        if key in chapters:
            raise ValueError(path)
        chapters[key] = meta, body
    assert sorted(chapters) == list(range(1, 21))
    leaves = "".join(
        f'<path d="M160 175 Q{160+side*(20+4*i)} {60+10*i} {160+side*(90+6*i)} {18+14*i}"/>'
        for side in (-1, 1) for i in range(10))
    qr = qrcode.QRCode(border=4)
    qr.add_data(SITE)
    matrix = qr.get_matrix()
    size = len(matrix)
    modules = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(matrix)
                      for x, dark in enumerate(row) if dark)
    cover = f"""<article class="cover">BEYOND THE SCIENCE OF READING
    <b>超越阅读科学</b><div>让读写教学与学习科学相结合</div>
    <p>娜塔莉 · 韦克斯勒　 Natalie Wexler</p>
    <svg viewBox="0 0 320 190"><circle cx="160" cy="58" r="41" fill="#f69c60"/>
    <g fill="none" stroke="#fff1ce" stroke-width="2.5">{leaves}</g></svg>
    <footer><a href="{SITE}"><svg viewBox="0 0 {size} {size}">
    <rect width="{size}" height="{size}" fill="white"/>
    <path d="{modules}" fill="#103c38"/></svg>
    简体中文校订版 · 修订号 1.1　 /　 原著由 ASCD 出版<br>
    <span>{SITE[8:-1]}</span><br>扫码在线阅读与下载最新版</a></footer></article>"""
    toc, parts = [], []
    for key, (meta, body) in sorted(chapters.items()):
        m = {k: escape(str(v)) for k, v in meta.items()}
        label = m["nav"] if m["mode"] != "chapter" else m["title"]
        toc.append(f'<a href="#s{key}"><b>{m["number"]}</b>{label}</a>')
        body = re.sub(r'\]\((?:[^)]+\.html)#(p\d+)\)', r'](#\1)', body)
        if m["mode"] == "index":
            body = body.replace("\n  - ", "\n    - ")
        rendered = markdown.markdown(body, extensions=["tables", "sane_lists"])
        parts.append(f"""<section id="s{key}" class="{m['mode']}">
        <header><b data-name="{m['nav']}">{m['section']}</b>
        <h1>{m['title']}</h1><div>{m['original']}</div></header>{rendered}</section>""")
    nav = '<nav><h1>目录</h1>' + ''.join(toc) + (
        '<p>目录右侧为本译本页码。正文页边数字与索引沿用原书印刷页码。'
        '简体中文译稿经人工智能辅助翻译，未经出版社审定。</p></nav>')
    doc = ('<!doctype html><html lang="zh-CN"><meta charset="utf-8">'
           '<title>超越阅读科学：让读写教学与学习科学相结合（简体中文校订版 · 修订号 1.1）</title>'
           '<meta name="author" content="Natalie Wexler"><style>' + CSS +
           '</style><body>' + cover + nav + ''.join(parts) + '</body></html>')
    OUT.parent.mkdir(exist_ok=True)
    HTML(string=doc).write_pdf(OUT)


if __name__ == "__main__":
    build()
