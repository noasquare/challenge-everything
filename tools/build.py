#!/usr/bin/env python3
"""Build a static GitHub Pages site from the canonical Markdown. Requires Pandoc."""
import html, re, subprocess
from pathlib import Path
from urllib.parse import urlsplit
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs'
REPO = 'https://github.com/noasquare/challenge-everything'
PAGES = {
'index.html': ('README.md','en','zh/index.html'),
'zh/index.html': ('README.zh-CN.md','zh-CN','index.html'),
'book.html': ('book/README.md','en',None),
'protocol.html': ('CHALLENGE.md','en',None),
'manifesto.html': ('MANIFESTO.md','en',None),
'evidence.html': ('evidence/README.md','en',None),
'debate.html': ('debates/001-power-and-ai.md','en',None),
'cases.html': ('cases/README.md','en',None),
'contribute.html': ('CONTRIBUTING.md','en',None),
'license-content.html': ('LICENSE-CONTENT.md','en',None),
'en/preface.html': ('book/en/00-preface.md','en','zh/preface.html'),
'zh/preface.html': ('book/zh/00-preface.md','zh-CN','en/preface.html'),
'en/01.html': ('book/en/01-energy-made-ai-possible.md','en','zh/01.html'),
'zh/01.html': ('book/zh/01-energy-made-ai-possible.md','zh-CN','en/01.html'),
'en/06a.html': ('book/en/06a-dual-recursion.md','en','zh/06a.html'),
'zh/06a.html': ('book/zh/06a-dual-recursion.md','zh-CN','en/06a.html'),
}
REVERSE = {v[0]: k for k,v in PAGES.items()}
def build():
    for dest, (src, lang, sibling) in PAGES.items():
        relative = '../' * dest.count('/')
        source = (ROOT / src).read_text()
        title = html.escape(source.splitlines()[0].removeprefix('# '))
        body = subprocess.check_output(['pandoc','-f','gfm','-t','html5'],input=source,text=True)
        def resolve(match):
            url = urlsplit(html.unescape(match[1]))
            if url.scheme or url.netloc or not url.path:
                return match[0]
            key = (ROOT / Path(src).parent / url.path).resolve().relative_to(ROOT).as_posix()
            href = relative + REVERSE[key] if key in REVERSE else REPO + '/blob/main/' + key
            if url.fragment:
                href += '#' + url.fragment
            return 'href="' + html.escape(href, quote=True) + '"'
        body = re.sub(r'href="([^"]+)"',resolve,body)
        zh = lang == 'zh-CN'
        target = sibling or ('index.html' if zh else 'zh/index.html')
        switch = 'English' if zh else '简体中文'
        nav = [('index.html' if not zh else 'zh/index.html','Home' if not zh else '首页'),
               ('book.html','Book' if not zh else '目录'),
               ('protocol.html','Protocol' if not zh else '协议'),
               ('evidence.html','Evidence' if not zh else '证据')]
        links = ' '.join(f'<a href="{relative}{href}">{label}</a>' for href,label in nav)
        text = f"""<!doctype html>
<html lang="{lang}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Challenge Everything</title><link rel="stylesheet" href="{relative}style.css"></head>
<body><a class="skip" href="#content">{'跳到正文' if zh else 'Skip to content'}</a>
<header><nav aria-label="{'站点导航' if zh else 'Site navigation'}">{links}
<a class="lang" href="{relative}{target}" hreflang="{'en' if zh else 'zh-CN'}">{switch}</a></nav></header>
<main id="content"><p class="eyebrow">OPEN-SOURCE THINKING · GENESIS 0.1.0</p>{body}</main>
<footer><a href="{REPO}">GitHub</a> · <a href="{REPO}/issues">{'质疑或纠错' if zh else 'Challenge a claim'}</a> · <a href="{relative}license-content.html">CC BY-SA 4.0</a></footer>
</body></html>"""
        targetfile = OUT / dest
        targetfile.parent.mkdir(exist_ok=True,parents=True)
        targetfile.write_text(text)
if __name__ == '__main__': build()
