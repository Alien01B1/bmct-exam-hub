import re, json, glob, html, sys
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))

def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)

def strip(s):
    return re.sub(r'\*\*', '', s)

units, qs, gloss = [], [], []
cur_u = cur_t = None
for f in sorted(glob.glob('data/*.txt')):
    blocks = open(f, encoding='utf-8').read().split('\n\n')
    for b in blocks:
        lines = [l.rstrip() for l in b.strip().split('\n') if l.strip()]
        if not lines: continue
        rest = []
        for l in lines:
            if l.startswith('@U '):
                uid, name, sub = [x.strip() for x in l[3:].split('|')]
                cur_u = uid; units.append({'id': uid, 'name': name, 'sub': sub})
            elif l.startswith('@T '):
                cur_t = l[3:].strip()
            elif l.startswith('@G '):
                t, m = l[3:].split('::', 1)
                gloss.append({'u': cur_u, 't': t.strip(), 'm': m.strip()})
            else:
                rest.append(l)
        if not rest: continue
        q = {'unit': cur_u, 'topic': cur_t, 'important': False, 'mnemonic': '', 'hinglish': '', 'diagram': ''}
        lead = ''; bullets = []; nums = []; table = []; ex = ''
        for l in rest:
            if l.startswith('Q: '): q['q'] = l[3:]
            elif l.startswith('TY: '): q['type'] = l[4:].strip()
            elif l == 'IMP': q['important'] = True
            elif l.startswith('A: '): lead = l[3:]
            elif l.startswith('- '): bullets.append(l[2:])
            elif re.match(r'^\d+\. ', l): nums.append(re.sub(r'^\d+\. ', '', l))
            elif l.startswith('|'): table.append([c.strip() for c in l.strip('|').split('|')])
            elif l.startswith('Ex: '): ex = l[4:]
            elif l.startswith('K: '): q['keywords'] = [k.strip() for k in l[3:].split(';') if k.strip()]
            elif l.startswith('M: '): q['marks_split'] = l[3:]
            elif l.startswith('MN: '): q['mnemonic'] = l[4:]
            elif l.startswith('H: '): q['hinglish'] = l[3:]
            elif l.startswith('D: '): q['diagram'] = l[3:].strip()
            else: print('UNPARSED', f, l[:60]); sys.exit(1)
        for k in ('q', 'type', 'keywords', 'marks_split'):
            if k not in q: print('MISSING', k, f, rest[0][:50]); sys.exit(1)
        h = f'<p class="lead">{inline(lead)}</p>'
        if table:
            h += '<div class="tw"><table' + (' class="stack"' if len(table[0])>=3 else '') + '><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in table[0]) + '</tr></thead><tbody>'
            for r in table[1:]:
                h += '<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>'
            h += '</tbody></table></div>'
        if nums: h += '<ol>' + ''.join(f'<li>{inline(x)}</li>' for x in nums) + '</ol>'
        if bullets: h += '<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in bullets) + '</ul>'
        if ex: h += f'<p class="ex"><span>Example</span> {inline(ex)}</p>'
        q['answer_html'] = h
        q['lead'] = strip(lead)
        plain = ' '.join([lead] + nums + bullets + [' '.join(r) for r in table] + [ex])
        q['_words'] = len(strip(plain).split())
        qs.append(q)

for i, q in enumerate(qs): q['id'] = f"{q['unit']}-{i}"
# report
from collections import Counter
c = Counter(q['unit'] for q in qs)
print('TOTAL', len(qs))
for u in units: print(f"{u['id']:9} {c[u['id']]:3}  {u['name']}")
over = [(q['_words'], q['q']) for q in qs if q['_words'] > 100]
print('over100', len(over)); [print(' ', w, t) for w, t in sorted(over, reverse=True)]
ws = [q['_words'] for q in qs]; print('words min/avg/max', min(ws), sum(ws)//len(ws), max(ws))
print('types', Counter(q['type'] for q in qs))
print('important', sum(q['important'] for q in qs), 'gloss', len(gloss))
print('diagrams', sorted(set(q['diagram'] for q in qs if q['diagram'])))
for q in qs: del q['_words']
json.dump({'units': units, 'qs': qs, 'gloss': gloss}, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False)
