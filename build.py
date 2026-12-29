#!/usr/bin/env python3
"""Compile the portfolio's Markdown sources into static HTML under docs/."""
from pathlib import Path
import html, re, shutil, subprocess, json, sys, tempfile
from urllib.parse import quote
import yaml

ROOT=Path(__file__).resolve().parent
CONTENT=ROOT/'content'
OUT=ROOT/'docs'
ASSETS=ROOT/'site-assets'
PROFILE=json.loads((ROOT/'profile.json').read_text(encoding='utf-8'))
NAME=PROFILE['name']; GH=PROFILE['github']
MARK="".join(word[0].upper() for word in NAME.split() if word)[:2]
PROJECTS=PROFILE.get('projects',{})
IMAGE_EXTENSIONS={'.png','.jpg','.jpeg','.webp','.gif','.svg','.avif'}
def esc(v): return html.escape(str(v), quote=True)
def read_md(path):
    src=path.read_text(encoding='utf-8')
    match=re.match(r'^---\s*\n(.*?)\n---\s*\n',src,flags=re.S)
    if match:
        return yaml.safe_load(match.group(1)) or {},src[match.end():].strip()
    return {},src
def md_html(body,prefix):
    # Hugo-root-relative image links become portable on file:// and project Pages.
    body=re.sub(r'\]\(/assets/',']('+prefix+'assets/',body)
    val=subprocess.run(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=body,text=True,capture_output=True,check=True).stdout
    val=re.sub(r'<table\b[^>]*>',lambda m:'<div class="table-wrap">'+m.group(0),val).replace('</table>','</table></div>')
    # Pandoc uses inline images for GFM. Let readers open full-size architecture diagrams.
    val=re.sub(r'<img\b[^>]*src="([^"]+)"[^>]*>',lambda m:'<a href="'+m.group(1)+'" target="_blank" rel="noopener" aria-label="開啟原始圖片">'+m.group(0).replace('<img ','<img loading="lazy" decoding="async" ',1)+'</a>',val)
    return val
def href(prefix,path): return prefix+path
def page(prefix,active,title,description,main):
    links=[('home','首頁','index.html'),('projects','作品集','projects/index.html'),('skills','技術專長','skills/index.html'),('about','關於我','about/index.html')]
    nav=''.join(f'<a href="{prefix}{url}"'+(' aria-current="page"' if key==active else '')+f'>{label}</a>' for key,label,url in links)
    return f'''<!doctype html>
<html lang="zh-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{esc(description)}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">
<title>{esc(title)} · {esc(NAME)}</title>
<link rel="icon" href="{prefix}favicon-32x32.png">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}portfolio.css">
<script src="{prefix}portfolio.js" defer></script>
</head>
<body><a class="skip" href="#main">跳至主要內容</a>
<header class="site-header"><div class="wrap nav"><a href="{prefix}index.html" class="brand"><span class="mark">{esc(MARK)}</span>{esc(NAME)}</a><button class="menu-toggle" aria-controls="main-nav" aria-expanded="false">選單 ☰</button><nav class="nav-links" id="main-nav" aria-label="主選單">{nav}<a class="github" href="{esc(GH)}" target="_blank" rel="noopener noreferrer">GitHub ↗</a></nav></div></header>
<main id="main" class="wrap">{main}</main>
<footer class="footer"><div class="wrap"><span>© {esc(NAME)} · IT Infrastructure &amp; Cybersecurity</span><a href="{esc(GH)}" target="_blank" rel="noopener noreferrer">GitHub ↗</a></div></footer>
</body></html>'''
def write(path,content):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content,encoding='utf-8')
def get_projects():
    arr=[]
    for folder in sorted((CONTENT/'projects').iterdir()):
        if not folder.is_dir() or not (folder/'index.md').exists(): continue
        meta, body=read_md(folder/'index.md')
        if meta.get('draft'):continue
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',folder.name):
            raise ValueError(f'Invalid project folder name: {folder.name}')
        cover=next((f for f in sorted(folder.glob('feature.*')) if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS),None)
        custom=PROJECTS.get(folder.name,{})
        arr.append(dict(slug=folder.name,meta=meta,body=body,cover=cover.name if cover else '',folder=folder,title=custom.get('title',meta.get('title',folder.name)),categories=custom.get('categories',meta.get('categories',['network'])),category=custom.get('category',meta.get('category','企業網路')),tech=custom.get('tech',meta.get('tech',''))))
    return sorted(arr,key=lambda p:(p['meta'].get('weight',100),p['slug']))
def card(p,prefix):
    base=prefix+'projects/'+p['slug']+'/'
    label=esc(p['title']); summary=esc(p['meta'].get('summary',p['meta'].get('description','')))
    cover=f'<a class="cover" href="{base}index.html" tabindex="-1" aria-hidden="true"><img src="{base+esc(p["cover"])}" alt="" loading="lazy" decoding="async"></a>' if p['cover'] else f'<div class="cover cover-placeholder" aria-hidden="true">{esc(MARK)}</div>'
    return f'<article class="project-card" data-categories="{esc(",".join(p["categories"]))}" data-keywords="{esc(p["tech"])}">{cover}<div class="card-body"><span class="tag">{esc(p["category"])}</span><h3><a href="{base}index.html">{label}</a></h3><p>{summary}</p><a class="card-bottom" href="{base}index.html" aria-label="閱讀專案：{label}"><span>{esc(p["tech"])}</span><span aria-hidden="true">閱讀案例 ↗</span></a></div></article>'
def listing(arr,prefix):
    if not arr:
        return '<div class="empty-portfolio"><strong>尚未發布專案</strong><p>後續將在這裡分享自己的工程實務、架構規劃與技術紀錄。</p></div>'
    filters=[('all','全部'),('network','企業網路'),('security','資訊安全'),('infra','基礎架構')]
    btns=''.join(f'<button type="button" class="filter" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{label}</button>' for k,label in filters)
    return f'<div class="filters" aria-label="專案分類">{btns}<input class="search" type="search" aria-label="搜尋專案" placeholder="搜尋專案或技術…" autocomplete="off"></div><p id="results" role="status" style="font-size:12px;color:var(--muted);margin:0 0 12px">顯示 {len(arr)} 個專案</p><div class="grid">{"".join(card(p,prefix) for p in arr)}</div><p class="empty" hidden>找不到符合條件的專案，請試試其他關鍵字或分類。</p>'
def build_into(destination):
    global OUT
    OUT=destination
    shutil.copytree(ASSETS,OUT)
    write(OUT/'.nojekyll','')
    arr=get_projects()
    feat=next((p for p in arr if p['slug']==PROFILE.get('featured')),arr[0] if arr else None)
    placeholder=f'<div class="hero-placeholder" aria-hidden="true"><span class="hero-monogram">{esc(MARK)}</span></div>'
    if feat:
        visual=f'<img src="projects/{feat["slug"]}/{esc(feat["cover"])}" alt="{esc(feat["title"])} 封面" fetchpriority="high">' if feat["cover"] else placeholder
        hero_visual=f'<a class="hero-visual" href="projects/{feat["slug"]}/index.html">{visual}<div class="hero-label"><div><small>Featured project · 精選專案</small><strong>{esc(feat["title"])}</strong></div><span class="arrow" aria-hidden="true">↗</span></div></a>'
    else:
        hero_visual=f'<div class="hero-visual">{placeholder}<div class="hero-label"><div><small>Jett Huang</small><strong>技術作品集 · 專案陸續更新</strong></div></div></div>'
    hero=f'''<section class="hero"><div>
<p class="eyebrow">IT Infrastructure / Cybersecurity</p>
<h1>{esc(NAME)}<span>{esc(PROFILE['headline'])}</span></h1>
<p class="intro">{esc(PROFILE['intro'])}</p>
<div class="actions"><a class="btn" href="#work">瀏覽作品集 <span aria-hidden="true">↓</span></a><a class="btn secondary" href="about/index.html">關於我 <span aria-hidden="true">↗</span></a></div></div>
{hero_visual}</section>
<div class="expertise" aria-label="專業領域"><div><strong>企業網路</strong><span>Network / HA / Switching</span></div><div><strong>網路安全</strong><span>NGFW / VPN / Policies</span></div><div><strong>系統與儲存</strong><span>Virtualization / NAS / SAN</span></div><div><strong>建置與維運</strong><span>Troubleshooting / Documentation</span></div></div>
<section class="section" id="work"><div class="section-head"><div><h2>專案作品集</h2><p>企業網路、資訊安全與基礎架構的建置、移轉及問題排除紀錄。</p></div><a class="text-link" href="projects/index.html">所有專案 ↗</a></div>{listing(arr,'')}</section>
<section class="about-band"><div><h2>從架構規劃到現場驗證</h2><p>專注於企業網路、安全防護與 IT 基礎架構，持續記錄技術實務與學習心得。</p></div><a class="btn" href="skills/index.html">查看技術專長 ↗</a></section>'''
    write(OUT/'index.html',page('','home','個人作品集',PROFILE['intro'],hero))
    pmain=f'<section class="page-title"><h1>專案作品集</h1><p>從現況盤點、架構規劃到建置驗證，整理實際參與的企業 IT 專案。</p></section><section class="section" style="padding-top:0">{listing(arr,"../")}</section>'
    write(OUT/'projects/index.html',page('../','projects','專案作品集','企業網路與資訊安全專案紀錄',pmain))
    for p in arr:
        base=OUT/'projects'/p['slug'];base.mkdir(parents=True,exist_ok=True)
        for f in p['folder'].rglob('*'):
            if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS:
                target=base/f.relative_to(p['folder']);target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,target)
        article=md_html(p['body'],'../../')
        headings=re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>',article,flags=re.S)
        toclinks=''.join(f'<li class="{"sub" if level=="3" else ""}"><a href="#{esc(ident)}">{text}</a></li>' for level,ident,text in headings)
        toc=f'<aside class="toc" aria-label="文章目錄"><strong>文章目錄</strong><ul>{toclinks}</ul></aside>' if toclinks else ''
        heroimg=f'<img class="hero-img" src="{esc(p["cover"])}" alt="{esc(p["title"])} 封面">' if p['cover'] else ''
        summary=esc(p['meta'].get('summary',p['meta'].get('description','')))
        main=f'<article><header class="article-top"><div class="crumb"><a href="../../index.html">首頁</a> / <a href="../index.html">作品集</a> / {esc(p["category"])}</div><span class="tag">{esc(p["tech"])}</span><h1>{esc(p["title"])}</h1><p class="summary">{summary}</p>{heroimg}</header><div class="article-grid"><div class="prose">{article}<div class="back-row"><a class="btn secondary" href="../index.html">← 返回作品集</a></div></div>{toc}</div></article>'
        write(base/'index.html',page('../../','projects',p['title'],p['meta'].get('description',p['title']),main))
    for slug in ('about','skills'):
        meta,body=read_md(CONTENT/slug/'index.md')
        title='關於我' if slug=='about' else '技術專長'
        if slug=='skills':
            items=re.split(r'^## (.+)$',body,flags=re.M)
            cards=''.join(f'<section class="skill-card"><h2>{esc(items[i])}</h2>{md_html(items[i+1],"../")}</section>' for i in range(1,len(items),2))
            inner='<div class="skills-grid">'+cards+'</div>'
        else:
            # Avoid duplicating the page heading (the original source starts with the same heading).
            body=re.sub(r'^## 關於我\s*','',body,count=1)
            inner='<div class="prose">'+md_html(body,'../')+f'<div class="back-row"><a href="{esc(GH)}" class="btn secondary" target="_blank" rel="noopener noreferrer">GitHub 個人頁 ↗</a></div></div>'
        main=f'<section class="plain-page"><div class="page-title"><h1>{title}</h1><p>{esc(meta.get("description",""))}</p></div>{inner}</section>'
        write(OUT/slug/'index.html',page('../',slug,title,meta.get('description',title),main))
    return len(arr)

def build():
    if not shutil.which('pandoc'):raise SystemExit('Please install Pandoc before running build.py.')
    target=ROOT/'docs'
    if target.is_symlink():raise SystemExit('Refusing to replace a symlink at docs/.')
    # Stage and validate first, so a failed build cannot erase the current site.
    with tempfile.TemporaryDirectory(prefix='.portfolio-build-',dir=ROOT) as tmp:
        staged=Path(tmp)/'docs'
        count=build_into(staged)
        subprocess.run([sys.executable,str(ROOT/'validate.py'),str(staged)],check=True)
        backup=Path(tmp)/'previous'
        if target.exists():target.rename(backup)
        try:staged.rename(target)
        except BaseException:
            if backup.exists():backup.rename(target)
            raise
    print(f'Built {count} projects and {len(list(target.rglob("index.html")))} HTML pages in docs/.')

if __name__=='__main__':build()
