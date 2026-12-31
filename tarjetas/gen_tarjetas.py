"""Tarjetitas de agradecimiento (4,5 x 6 cm), 16 por hoja A4, mismo estilo acuarela del atril.
   python3 tarjetas/gen_tarjetas.py  -> tarjetas/tarjeta.html (una) y tarjetas/hoja_a4.html (16 con marcas de corte)"""
import os, sys, re, importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); AT=os.path.join(HERE,'..','atril'); sys.path.insert(0,AT)
import whales3 as W
src=open(os.path.join(AT,'gen_acuarela2.py')).read()
# helpers de dibujo del atril (sin ejecutar su salida)
code=src[src.index("def jelly"):src.index("src=open(")]
exec(code, globals())
defs=re.search(r'<defs>.*?</defs>',open(os.path.join(AT,'atril_acuarela.html')).read(),re.S).group(0)
F='Dancing Script, cursive'
INK='#1f4656'
# tarjeta dibujada en 300 x 400 unidades (proporción 3:4), impresa a 45 x 60 mm
def card(uid):
    d=defs
    body=f'''
<rect width="300" height="400" fill="#fbf8f1"/><rect width="300" height="400" filter="url(#paper)"/>
<g filter="url(#blot)" opacity=".35"><ellipse cx="230" cy="40" rx="150" ry="90" fill="#f7dcc6"/><ellipse cx="60" cy="150" rx="150" ry="90" fill="#dcebf0"/></g>
<rect x="12" y="12" width="276" height="376" rx="12" fill="none" stroke="#9cc0cf" stroke-width="1.6" opacity=".8" filter="url(#ink)"/>
<circle cx="150" cy="32" r="9" fill="none" stroke="#b9cfd8" stroke-width="1.2" stroke-dasharray="3 3"/>
{sparkle(58,60,1.3)}{sparkle(246,84,1.1,"#e3a48b")}{sparkle(40,196,.9,"#8fb4c6")}{sparkle(262,214,1)}
<text x="150" y="104" text-anchor="middle" font-family="{F}" font-weight="700" font-size="54" fill="{INK}">¡Gracias</text>
<text x="150" y="156" text-anchor="middle" font-family="{F}" font-weight="700" font-size="54" fill="{INK}">por venir!</text>
<text x="150" y="190" text-anchor="middle" font-family="{F}" font-weight="500" font-size="23" fill="#4d6f7d">por celebrar la llegada de</text>
<text x="150" y="240" text-anchor="middle" font-family="{F}" font-weight="600" font-size="50" fill="#2f6f86">Eduardo</text>
<g transform="translate(150 256)" filter="url(#ink)" fill="none" stroke="#d98f73" stroke-width="1.6" stroke-linecap="round"><path d="M-62 0q8-6 16 0t16 0 16 0M14 0q8-6 16 0t16 0 16 0"/></g>{shell(150,258,.55)}
<g filter="url(#blot)" opacity=".75"><path d="M0 318C60 306 120 322 180 312S270 306 300 314V400H0Z" fill="#cfe4ec"/></g>
<g transform="translate(14 262) scale(.105)">{W.whale("#7fa8d9","#4f78b4",extra=W.GLASSES)}</g>
<g transform="translate(286 266) scale(-.098 .098)">{W.whale("#9cbde6","#6a91c8",extra=W.LASHES+W.BOW)}</g>
<g transform="translate(110 306) scale(.06)">{W.whale("#b3d0ee","#7ca2d2",extra=W.HAT)}</g>
<g filter="url(#brush)" fill="none" stroke="#a9cbd9" stroke-width="3" stroke-linecap="round" opacity=".8"><path d="M8 336q30-8 60 0t60 0 60 0 60 0 60 0"/></g>
{bubbles([(150,300,2.4),(156,288,1.6),(232,300,2)])}
<text x="150" y="364" text-anchor="middle" font-family="{F}" font-weight="600" font-size="19" fill="{INK}">Con cariño, familia Alarcón Bolados</text>
<text x="150" y="382" text-anchor="middle" font-family="{F}" font-weight="500" font-size="16" fill="#4d6f7d">9 · enero · 2027</text>'''
    return d, body
HEAD='<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{t}</title><link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@500;600;700&display=swap" rel="stylesheet"><style>@page{{size:{w}mm {h}mm;margin:0}}*{{margin:0;padding:0}}html,body{{width:{w}mm;height:{h}mm;background:#fff}}svg{{display:block;width:{w}mm;height:{h}mm}}</style></head><body>'
d,b=card('c')
open(os.path.join(HERE,'tarjeta.html'),'w').write(HEAD.format(t='Tarjeta',w=45,h=60)+f'<svg viewBox="0 0 300 400" xmlns="http://www.w3.org/2000/svg">{d}{b}</svg></body></html>')
# hoja A4: 4 x 4, 45x60 mm, sin separación, centrada, con marcas de corte
W_,H_=210,297; CW,CH,N=45,60,4; ox,oy=(W_-CW*N)/2,(H_-CH*N)/2
parts=[]
d,b=card('s')
parts.append(d)
parts.append(f'<symbol id="card" viewBox="0 0 300 400">{b}</symbol>')
for r in range(N):
    for c in range(N):
        parts.append(f'<use href="#card" x="{ox+c*CW}" y="{oy+r*CH}" width="{CW}" height="{CH}"/>')
m=[]
for i in range(N+1):
    x=ox+i*CW; m+= [f'M{x} {oy-8}V{oy-2}', f'M{x} {oy+CH*N+2}V{oy+CH*N+8}']
    y=oy+i*CH; m+= [f'M{ox-8} {y}H{ox-2}', f'M{ox+CW*N+2} {y}H{ox+CW*N+8}']
parts.append(f'<path d="{" ".join(m)}" stroke="#666" stroke-width=".2"/>')
parts.append(f'<text x="{W_/2}" y="{H_-6}" text-anchor="middle" font-family="sans-serif" font-size="3" fill="#999">Tarjetas 4,5 x 6 cm · imprimir al 100 % (tamaño real) · cortar por las marcas · perforar en el círculo</text>')
open(os.path.join(HERE,'hoja_a4.html'),'w').write(HEAD.format(t='Hoja A4',w=W_,h=H_)+f'<svg viewBox="0 0 {W_} {H_}" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg></body></html>')
print('ok')
