"""Genera las páginas publicadas a partir de las fuentes.

  python3 tools/build.py

- invitacion-web/src.html -> invitacion-web/index.html (mapa incrustado) y docs/index.html (GitHub Pages)
- regalos-web/src.html    -> docs/regalos/index.html
regalos-web/fallback.json es la lista de respaldo (se usa solo si la hoja no responde).
"""
import base64, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)

inv = open(P('invitacion-web/src.html')).read()
b64 = base64.b64encode(open(P('docs/mapa.jpg'), 'rb').read()).decode()
open(P('invitacion-web/index.html'), 'w').write(inv.replace('MAP_SRC', 'data:image/jpeg;base64,' + b64))
d = open(P('docs/index.html')).read()
head = d[:d.index('<body>') + len('<body>\n')]
open(P('docs/index.html'), 'w').write(head + inv.replace('MAP_SRC', 'mapa.jpg') + '\n</body>\n</html>\n')

src = open(P('regalos-web/src.html')).read()
api = 'https://script.google.com/' + re.search(r'macros/s/[A-Za-z0-9_-]+/exec', inv).group(0)
pod = re.search(r'<svg class="pod".*?\n    </svg>', inv, re.S).group(0)
jel = re.findall(r'<div class="hj" style="[^"]*">.*?</svg></div>', inv, re.S)
pos = ['left:2%;top:44%', 'right:3%;top:52%', 'left:8%;top:74%']
jhtml = ''.join(re.sub(r'style="(left|right):[^;]+;top:[^;]+;', f'style="{p};', j, count=1) for j, p in zip(jel[:3], pos))
box = '<svg viewBox="0 0 40 40"><rect x="6" y="15" width="28" height="21" rx="4" fill="{c1}"/><rect x="4" y="11" width="32" height="8" rx="3" fill="{c2}"/><rect x="17.5" y="11" width="5" height="25" fill="#fffaf2"/><path d="M20 11c-3-7-11-7-11-3s7 3 11 3zM20 11c3-7 11-7 11-3s-7 3-11 3z" fill="#fffaf2"/></svg>'
cols = [('#e06d52', '#f08a70'), ('#8fcfcf', '#5aa8c6'), ('#ffd79a', '#e9a93a'), ('#c9b0f5', '#a98be8')]
boxes = ''.join(f'<span style="--x:{x}%;--s:{s}px;--d:{d}s;--dl:{dl}s">{box.format(c1=cols[i % 4][0], c2=cols[i % 4][1])}</span>'
                for i, (x, s, d, dl) in enumerate([(12, 26, 11, -2), (30, 18, 14, -8), (52, 22, 12, -5), (70, 28, 13, -10), (86, 20, 10, -3), (42, 16, 15, -12)]))
data = json.load(open(P('regalos-web/fallback.json')))
items = data['regalos'] if isinstance(data, dict) else data
for it in items: it['reservados'] = 0; it['faltan'] = it['necesita']
fb = json.dumps(items, ensure_ascii=False).replace('<', '\\u003c')
out = src.replace('SHEET_URL_HERE', api).replace('FALLBACK_DATA', fb).replace('POD_HERE', pod).replace('JELLIES_HERE', jhtml).replace('BOXES_HERE', boxes)
os.makedirs(P('docs/regalos'), exist_ok=True)
open(P('docs/regalos/index.html'), 'w').write(out)
print('ok:', len(items), 'regalos de respaldo')
