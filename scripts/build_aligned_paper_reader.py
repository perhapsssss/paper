"""Build the translated reader and Markdown from the paragraph alignment."""
import html
import json
import re
import sys
from pathlib import Path
from lxml import etree

REPO = Path(__file__).resolve().parents[1]
TEMPLATE = REPO/'papers/flexible-object-handling-ilc/translation-reading.html'

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def slug(text):
    return re.sub(r'[^a-z0-9]+','-',text.lower()).strip('-')

def native_math(markup):
    """Expand legacy MathML fences for browsers that implement MathML Core."""
    def expand(match):
        xml = etree.fromstring(match[0].encode('utf-8'))
        for fenced in xml.xpath('.//mfenced'):
            opening = fenced.get('open', '(')
            closing = fenced.get('close', ')')
            separators = ''.join(fenced.get('separators', ',').split())
            children = list(fenced)
            fenced.tag = 'mrow'
            fenced.attrib.clear()
            for child in children:
                fenced.remove(child)
            if opening:
                op = etree.SubElement(fenced, 'mo', fence='true', stretchy='true')
                op.text = opening
            for i, child in enumerate(children):
                if i and separators:
                    etree.SubElement(fenced, 'mo', separator='true').text = separators[min(i-1, len(separators)-1)]
                fenced.append(child)
            if closing:
                op = etree.SubElement(fenced, 'mo', fence='true', stretchy='true')
                op.text = closing
        return etree.tostring(xml, encoding='unicode', method='html')
    return re.sub(r'<math\b[^>]*>.*?</math>', expand, markup, flags=re.S) if '<mfenced' in markup else markup

def build(root):
    info=read_json(root/'paper-meta.json')
    rows=read_json(root/'alignment.json')
    title=html.escape(info['title'])
    authors=html.escape('、'.join(info['authors']))
    terms=[line.strip('|').split('|') for line in (root/'glossary.md').read_text(encoding='utf-8').splitlines()
           if line.startswith('| ') and not line.startswith('| English')]
    terms=[tuple(v.strip() for v in term) for term in terms if len(term)==4]
    roman=re.compile(r'^(?:[IVX]+-[A-Z]|\d+\.\d)')
    sections=[]; chinese=[]; parallel=[]; cn_md=[]; en_md=[]; refs=[]; refs_en=[]
    def first_term_fragment(s):
        # Match only visible text outside MathML and markup.
        parts=re.split(r'(<math\b.*?</math>|<[^>]+>)',s,flags=re.S)
        for i in range(0,len(parts),2):
            for eng,zh,_,_ in terms:
                if eng in unused and zh in parts[i]:
                    parts[i]=parts[i].replace(zh,f'<a class="term-link" href="#term-{slug(eng)}">{zh}</a>',1)
                    unused.remove(eng)
        return ''.join(parts)
    unused={t[0] for t in terms}
    for row in rows:
        ident=row['id']; kind=row['type']; en=native_math(row['source']); zh=native_math('\n\n'.join(row['translation']))
        if kind=='title':
            continue
        if kind=='reference-note':
            refs.append(zh); refs_en.append(en); continue
        if kind=='abstract':
            sections.append(('sec-abstract','摘要'))
            chinese.append(f'<h2 id="sec-abstract">摘要</h2><p>{first_term_fragment(zh)}</p>')
            cn_md.extend(['## 摘要',zh]); en_md.extend(['## Abstract',en])
        elif kind=='heading':
            level=3 if roman.search(en) else 2
            sections.append((ident,zh))
            chinese.append(f'<h{level} id="{ident}">{zh}</h{level}>')
            cn_md.append('#'*level+' '+zh); en_md.append('#'*level+' '+en)
        elif kind=='caption' and row.get('figure_html'):
            images=row['figure_html']
            chinese.append(f'<figure id="{ident}">{images}<figcaption>{zh}</figcaption></figure>')
            cn_md.append(f'{images}\n\n{zh}'); en_md.append(en)
        else:
            style='math-block' if kind=='equation' else 'body-block'
            chinese.append(f'<div id="{ident}" class="{style}">{first_term_fragment(zh)}</div>')
            cn_md.append(zh.strip()); en_md.append(en.strip())
        pair_id=('pair-eq-' if kind=='equation' else 'pair-')+ident
        inline_class='math-block' if kind=='equation' else ''
        parallel.append(f'<section class="pair" id="{pair_id}"><div class="source-left {inline_class}">{en}</div>'
                        f'<div class="translation-right {inline_class}">{zh}</div></section>')
    if refs:
        sections.append(('references','参考文献'))
        chinese.append('<h2 id="references">参考文献</h2><ol class="refs">'+''.join(f'<li>{s}</li>' for s in refs)+'</ol>')
        cn_md.extend(['## 参考文献',*refs]); en_md.extend(['## References',*refs_en])
    toc=''.join(f'<li><a href="#{i}">{label}</a></li>' for i,label in sections)
    term_list=''.join(f'<details id="term-{slug(eng)}"><summary>{html.escape(eng)}（{zh}）</summary><p>{note}</p></details>' for eng,zh,_,note in terms)
    credit=f'中文译读 · {authors}（原文作者）· <a href="{info["url"]}">原文出处</a>'
    if info['license']:
        credit+=f' · <a href="{info["license"]}">CC BY 4.0</a> · 正文译为中文，公式和原图保留'
    if info['key']=='2506.08639v1':
        credit+='。授权链接见 arXiv 对本版本的标注，随附 PDF 保留 IEEE 原版权页。'
    css=re.search(r'<style>(.*?)</style>',TEMPLATE.read_text(encoding='utf-8'),re.S)[1]
    css+='''figure{margin:1.6em 0}figcaption{font-size:.94em;color:#495663}
    .body-block{margin:1em 0;overflow-wrap:anywhere}.body-block,.math-block,.table-scroll,.source-left,.translation-right{min-width:0;overflow-x:auto}
    .math-block{margin:.7em 0}.eq-row{display:flex;align-items:center;justify-content:safe center;gap:.75em;min-width:max-content}
    .eq-number{color:#47535c;font-size:.9em}math[display=block]{margin:.65em 0}
    .pair{scroll-margin-top:4rem}h2,h3,details{scroll-margin-top:5rem}.refs li{padding-bottom:.65em}
    .credit{font-size:.83em;color:#556570}.mode-parallel nav,.mode-parallel .terms{display:none}
    .mode-parallel .layout{grid-template-columns:minmax(0,1fr);max-width:1250px}
    .translation-right,.source-left{overflow-wrap:anywhere}
    @media(max-width:1100px){.terms:target,.terms:has(details:target){display:block;position:static;max-height:none}}
    '''
    js="""function setMode(mode) {
        const bilingual = mode === 'parallel';
        document.body.classList.toggle('mode-parallel', bilingual);
        for (const [id, enabled] of [['zhBtn', !bilingual], ['parallelBtn', bilingual]]) {
            const button = document.getElementById(id);
            button.classList.toggle('active', enabled);
            button.setAttribute('aria-pressed', String(enabled));
        }
    }
    for (const link of document.querySelectorAll('.term-link')) {
        link.addEventListener('click', () => { document.querySelector(link.getAttribute('href')).open = true; });
    }"""
    page=f'''<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜论文译读室</title><style>{css}</style></head>
<body><header><strong>{title}</strong>
<button class="active" id="zhBtn" aria-pressed="true" onclick="setMode('zh')">中文阅读</button>
<button id="parallelBtn" aria-pressed="false" onclick="setMode('parallel')">中英对照</button>
<a class="tool" href="original.pdf" target="_blank" rel="noopener">原文 PDF ↗</a>
<button onclick="window.print()">打印 / 导出 PDF</button></header>
<div class="layout"><nav aria-label="章节目录"><strong>章节目录</strong><ul>{toc}</ul></nav>
<main><article class="chinese"><h1>{title}</h1><p>{authors}</p><p class="credit">{credit}</p>{''.join(chinese)}</article>
<article class="parallel"><h1>{title}</h1><p class="credit">{credit}</p>{''.join(parallel)}</article></main>
<aside class="terms"><h3>术语注释</h3>{term_list}</aside></div>
<script>{js}</script></body></html>
'''
    (root/'translation-reading.html').write_text(page,encoding='utf-8')
    (root/'translation').mkdir(exist_ok=True)
    (root/'translation/1-full-zh.md').write_text(f'# {info["title"]}\n\n{authors}\n\n'+'\n\n'.join(cn_md)+'\n',encoding='utf-8')
    (root/'source.md').write_text(f'# {info["title_original"]}\n\n'+'\n\n'.join(en_md)+'\n',encoding='utf-8')
    (root/'chapter-index.md').write_text('# 章节索引\n\n'+'\n'.join('- '+label for _,label in sections)+'\n',encoding='utf-8')

if __name__=='__main__':
    for arg in sys.argv[1:]: build(Path(arg))
