from pathlib import Path
import json, re, unicodedata
import fitz

root = Path(__file__).resolve().parent
doc = fitz.open(root / 'original.pdf')
pages = [p.get_text('blocks') for p in doc]
def normalize(text):
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'(?<=\w)-\n(?=[a-z])', '', text)
    return ' '.join(text.split()).replace('endeffector', 'end-effector')

def read_blocks(spec):
    groups = []
    for group in spec.split(';'):
        page, indices = group.split(':')
        selected = []
        for index in indices.split(','):
            start, _, end = index.partition('-')
            selected.extend(range(int(start), int(end or start) + 1))
        groups.append('\n'.join(pages[int(page)-1][i][4] for i in selected))
    return normalize('\n'.join(groups)).replace('Itera- tive', 'Iterative')

def write_json(name, data):
    (root / name).write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

for i, page in enumerate(doc, 1):
    (root / 'source-pages' / f'page-{i:02d}.txt').write_text(page.get_text(), encoding='utf-8')

references = []
for block in doc[5].get_text('dict')['blocks']:
    for line in block.get('lines', []):
        text = ''.join(span['text'] for span in line['spans']).strip()
        x, y, _, _ = line['bbox']
        if (x < 100 and y >= 330) or x >= 305:
            if x < 42 or (305 <= x < 307):
                references.append([])
            if references:
                references[-1].append(text)
refs = '\n\n'.join(normalize('\n'.join(lines)) for lines in references if lines)
freeman = ('Freeman, C.T. (2011). Constrained Point-to-Point Iterative Learning Control. '
           'IFAC Proceedings Volumes, 44(1), 3611–3616. doi:10.3182/20110828-6-IT-1002.00231.')
refs = re.sub(r'Freeman, C\.T\. \(2011\)\..*?(?=\n\n)', freeman, refs, flags=re.S)
figures = [(2,(307,69,557,168)),(5,(53,67,277,269)),(5,(315,67,546,270))]
for n, (page, rect) in enumerate(figures, 1):
    doc[page-1].get_pixmap(matrix=fitz.Matrix(3,3), clip=fitz.Rect(rect)).save(root/'assets/figures'/f'fig-{n:02d}.png')

raw = (root/'translation/aligned-zh.md').read_text(encoding='utf-8-sig')
parts = re.split(r'^<!-- ((?:(?:eq|fig|refs):)?\d+:[\d:;,-]+) -->\s*\n', raw, flags=re.M)
rows, figure_map, zh, en = [], [], [], []
section = '题名与摘要'
for spec, chunk in zip(parts[1::2], parts[2::2]):
    body = chunk.strip()
    mode, _, spec = spec.partition(':') if not spec[0].isdigit() else ('', '', spec)
    source = read_blocks(spec)
    note = ''
    kind = 'paragraph'
    if spec == '1:3':
        source = '## Abstract\n\n' + source.removeprefix('Abstract: ')
        kind = 'abstract'
    elif mode == 'eq':
        source = body
        kind = 'equation'
        note = 'PDF 的数学符号按版面转录成 LaTeX，原式号保留。'
    elif mode == 'fig':
        n = len(figure_map)+1
        kind = 'caption'
        if n == 3:
            source = source.split('To quantify', 1)[0].strip()
        caption = body.split('\n\n', 1)[1]
        figure_map.append(dict(id=f'fig-{n:02d}', source_page=figures[n-1][0],
                               path=f'assets/figures/fig-{n:02d}.png', caption_id=f'fig-{n:02d}-caption',
                               caption_zh=caption, status='cropped'))
    elif mode == 'refs':
        source = '## References\n\n'+refs
        body += '\n\n'+refs
        kind = 'reference-note'
    elif body.startswith('#'):
        heading = body.splitlines()[0]
        section = heading.lstrip('# ')
        kind = 'title' if heading.startswith('# ') else 'heading'
        if body == heading:
            source = heading.split(' ',1)[0]+' '+source
        elif spec == '2:8,9,11':
            heading_text, prose = source.split('For modeling',1)
            source = '### '+heading_text.strip()+'\n\nFor modeling'+prose
    elif spec == '5:13':
        source = 'To quantify'+source.split('To quantify',1)[1]
    elif spec == '3:17,18':
        source = 'Algorithm 1. Vibration free flexible object handling ILC.\n\n' + '\n'.join(
            f'{i+1}. {line}' for i,line in enumerate([
                'Require prior parameters and disturbance p⁰, d⁰.',
                'Compute u¹ = ocp(p⁰, d⁰).',
                'Set i = 1. While i ≤ i_max, perform the following steps.',
                'Measure the system response ỹⁱ = system_response_measurement(uⁱ).',
                'Estimate pⁱ = parameter_estimation(ỹⁱ, uⁱ, pⁱ⁻¹).',
                'Estimate dⁱ = disturbance_estimation(ỹⁱ, uⁱ, pⁱ, dⁱ⁻¹).',
                'Compute uⁱ⁺¹ = ocp(pⁱ, dⁱ, uⁱ).',
                'Increment i by 1.',
            ]))
        note = '算法英文按原文步骤重排。'
    if spec in ('3:4','2:13','2:7','2:14','3:31,32;4:0','4:18','4:21,22'):
        ends = {'3:4':'filtered with a first-order low-pass filter:', '2:13':'in the robot’s base frame',
                '2:7':'manipulators dynamics:', '4:18':'model information', '4:21,22':'where τk'}
        if spec in ends:
            end = ends[spec]
            if spec == '4:21,22':
                source = 'where τk'+source.split(end,1)[1]
            elif end in source:
                source = source.split(end,1)[0]+end
        if spec == '3:31,32;4:0' and 'where P is' in source:
            source = 'where P is'+source.split('where P is',1)[1]
        if spec == '2:14':
            source = source.split('θ = fp',1)[0]
    if kind == 'equation':
        ident = f'eq-{len([r for r in rows if r["type"]=="equation"])+1:02d}'
    elif kind == 'caption':
        ident = figure_map[-1]['caption_id']
    else:
        ident = f'block-{len(rows)+1:03d}'
    source = ''.join(c for c in source if ord(c) >= 32 or c in '\n\t')
    rows.append(dict(id=ident, type=kind, section=section, source_ids=[spec],
                     translation_ids=['zh-'+ident], source=source, translation=[body], notes=note))
    zh.append(body)
    en.append(source)

(root/'translation/1-full-zh.md').write_text('\n\n'.join(zh)+'\n', encoding='utf-8')
(root/'source.md').write_text('\n\n'.join(en)+'\n', encoding='utf-8')
write_json('alignment.json', rows)
write_json('figure-map.json', figure_map)
print(f'{len(rows)} aligned blocks, {len(refs.split(chr(10)*2))} references')
