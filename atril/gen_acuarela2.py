import os, sys, re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import whales3 as W
FONT='Dancing Script, cursive'
def jelly(x,y,s,c1,c2):
    return f'''<g transform="translate({x} {y}) scale({s})">
<g filter="url(#ink)" fill="none" stroke="{c2}" stroke-width="2.2" stroke-linecap="round" opacity=".8"><path d="M-14 4q-5 12 2 24t-2 24"/><path d="M-4 6q4 12-2 24t2 22"/><path d="M6 6q-4 12 2 24t-2 22"/><path d="M15 4q5 12-2 24t2 24"/></g>
<g filter="url(#wc)"><path d="M-24 6C-24-18-10-30 0-30S24-18 24 6c-6 4-12 2-16 0-4 3-12 3-16 0-4 2-10 4-16 0z" fill="{c1}" opacity=".85"/></g>
<circle cx="-7" cy="-6" r="2.2" fill="#2b2230"/><circle cx="7" cy="-6" r="2.2" fill="#2b2230"/><path d="M-3 0q3 3 6 0" stroke="#2b2230" stroke-width="1.4" fill="none" stroke-linecap="round"/>
<ellipse cx="-12" cy="-1" rx="3.4" ry="1.8" fill="#ef8f86" opacity=".6"/><ellipse cx="12" cy="-1" rx="3.4" ry="1.8" fill="#ef8f86" opacity=".6"/></g>'''
def crab(x,y,s,flip=1):
    return f'''<g transform="translate({x} {y}) scale({s*flip} {s})">
<g filter="url(#ink)" stroke="#c9634b" stroke-width="3" stroke-linecap="round" fill="none"><path d="M-16 6l-10 6M-16 10l-8 9M16 6l10 6M16 10l8 9M-12-2-22-10M12-2l10-8M-6-8v-8M6-8v-8"/></g>
<g filter="url(#wc)"><ellipse cx="0" cy="2" rx="20" ry="12" fill="#e8806a"/><circle cx="-24" cy="-14" r="7" fill="#e8806a"/><circle cx="24" cy="-14" r="7" fill="#e8806a"/></g>
<circle cx="-6" cy="-18" r="4" fill="#fff"/><circle cx="6" cy="-18" r="4" fill="#fff"/><circle cx="-5.5" cy="-17.5" r="2.1" fill="#2b2230"/><circle cx="6.5" cy="-17.5" r="2.1" fill="#2b2230"/>
<path d="M-5 5q5 4 10 0" stroke="#2b2230" stroke-width="1.6" fill="none" stroke-linecap="round"/></g>'''
def star(x,y,s,r=0,c='#eea07c'):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})" filter="url(#wc)"><path d="M0-40 11-12h29L17 6l9 28L0 17l-26 17 9-28-23-18h29z" fill="{c}" opacity=".9"/><g fill="#fff" opacity=".6"><circle cx="0" cy="-20" r="2.5"/><circle cx="12" cy="-4" r="2.5"/><circle cx="-12" cy="-4" r="2.5"/></g></g>'
def shell(x,y,s,c='#f2c6b0'):
    return f'<g transform="translate({x} {y}) scale({s})"><g filter="url(#wc)"><path d="M-14 6C-14-10 14-10 14 6Z" fill="{c}"/></g><g filter="url(#ink)" stroke="#b9826a" stroke-width="1.1" fill="none"><path d="M0 6V-6M0 6-7-4M0 6 7-4M-14 6h28"/></g></g>'
def bubbles(lst):
    return '<g filter="url(#ink)" fill="none" stroke="#7aa3bd" stroke-width="1.2" opacity=".75">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in lst)+'</g><g fill="#fff" opacity=".8">'+''.join(f'<circle cx="{x-r*.35:.1f}" cy="{y-r*.35:.1f}" r="{r*.25:.1f}"/>' for x,y,r in lst)+'</g>'
def seaweed(x, flip=1, s=1):
    return f'''<g transform="translate({x} 900) scale({flip*s} {s})" filter="url(#wc)">
 <path d="M0 0C-8-40 14-70 2-110S18-170 6-220" fill="none" stroke="#6fa38e" stroke-width="10" stroke-linecap="round" opacity=".62"/>
 <path d="M22 0c10-34-10-58 4-92s-6-56 6-86" fill="none" stroke="#9cc3b0" stroke-width="7" stroke-linecap="round" opacity=".55"/>
 <path d="M-20 0c-6-24 8-40-2-64" fill="none" stroke="#6e9f8c" stroke-width="6" stroke-linecap="round" opacity=".5"/></g>'''

def cloud(x,y,s):
    return f'''<g transform="translate({x} {y}) scale({s})"><g filter="url(#wc)"><path d="M-40 10C-44-4-30-14-18-8-14-24 8-28 16-14 30-20 44-8 38 6 50 10 46 22 34 20H-32C-46 22-50 12-40 10Z" fill="#ffffff" opacity=".95"/></g>
<g filter="url(#ink)" fill="none" stroke="#8fb4c6" stroke-width="1.3" stroke-linecap="round" opacity=".7"><path d="M-36 18C-46 16-46 6-38 6-40-6-26-12-18-6-12-20 8-24 15-12"/></g></g>'''
def sparkle(x,y,s,c="#d9a85e"):
    return f'<g transform="translate({x} {y}) scale({s})" filter="url(#ink)"><path d="M0-9C1-3 3-1 9 0 3 1 1 3 0 9-1 3-3 1-9 0-3-1-1-3 0-9Z" fill="{c}" opacity=".8"/></g>'
def gull(x,y,s):
    return f'<g transform="translate({x} {y}) scale({s})" filter="url(#ink)" fill="none" stroke="#5d7f8f" stroke-width="2" stroke-linecap="round"><path d="M-12 2Q-6-6 0 1Q6-6 12 2"/></g>'

src=open(os.path.join(HERE,'atril_acuarela.html')).read()
defs=re.search(r'<defs>.*?</defs>',src,re.S).group(0)
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Atril acuarela</title>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@500;600;700&display=swap" rel="stylesheet">
<style>@page {{ size: 610mm 910mm; margin: 0; }} *{{margin:0;padding:0}} html,body{{width:610mm;height:910mm;background:#fbf8f1}} svg{{display:block;width:610mm;height:910mm}}</style></head><body>
<svg viewBox="0 0 610 910" xmlns="http://www.w3.org/2000/svg">{defs}
<rect width="610" height="910" fill="#fbf8f1"/><rect width="610" height="910" filter="url(#paper)"/>
<!-- cielo de acuarela -->
<g filter="url(#blot)" opacity=".3">
  <ellipse cx="470" cy="120" rx="240" ry="150" fill="#f7dcc6"/>
  <ellipse cx="160" cy="320" rx="260" ry="180" fill="#dcebf0"/>
  <ellipse cx="400" cy="480" rx="280" ry="130" fill="#d5e8ee"/>
</g>
<g filter="url(#blot)" opacity=".6"><circle cx="520" cy="92" r="34" fill="#f6c9a6"/></g>
{cloud(70,170,1.05)}{cloud(548,236,.8)}{cloud(118,486,.7)}
{gull(470,58,1.1)}{gull(500,74,.8)}{gull(96,62,.9)}{gull(80,410,.7)}
<g transform="translate(305 594) scale(.9)"><g filter="url(#ink)" fill="none" stroke="#5d7f8f" stroke-width="1.4" stroke-linecap="round"><path d="M0 0v-26"/><path d="M-12 2h26l-4 5h-18z" fill="#e8a58c"/></g><g filter="url(#wc)"><path d="M1-25 14-2H1z" fill="#fffaf2"/><path d="M-1-20-11-2h10z" fill="#f3e4d0"/></g></g>
{sparkle(118,92,1.1)}{sparkle(500,128,.8)}{sparkle(96,250,.9,"#9cc0d6")}{sparkle(528,300,1,"#d9a85e")}{sparkle(150,372,.7,"#9cc0d6")}{sparkle(470,402,.8,"#e8a58c")}{sparkle(300,190,.6,"#d9a85e")}
{bubbles([(252,476,3),(260,458,2),(356,486,2.6),(364,468,1.8)])}
<!-- marco pintado -->
<g filter="url(#ink)" fill="none" stroke="#9cbfcd" stroke-width="1.3" opacity=".75"><rect x="20" y="20" width="570" height="870" rx="16"/></g>
<g filter="url(#ink)" fill="none" stroke="#e2bfa6" stroke-width=".9" opacity=".7" stroke-dasharray="3 5"><rect x="27" y="27" width="556" height="856" rx="12"/></g>


<!-- texto: una sola familia -->
<text x="305" y="112" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="62" fill="#24414f">¡Bienvenidos!</text>
<text x="305" y="160" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="34" fill="#4a6a78">al baby shower de</text>
<text x="300" y="262" text-anchor="middle" font-family="{FONT}" font-weight="600" font-size="118" fill="#24414f" transform="rotate(-3 300 262)">Eduardo</text>
<text x="318" y="362" text-anchor="middle" font-family="{FONT}" font-weight="600" font-size="118" fill="#24414f" transform="rotate(-3 318 362)">Alfonso</text>
<text x="305" y="428" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="34" fill="#4a6a78">Alarcón Bolados</text>
<g filter="url(#ink)" fill="none" stroke="#c98d6e" stroke-width="1.5" stroke-linecap="round"><path d="M214 450q11-7 22 0t22 0 22 0M332 450q11-7 22 0t22 0 22 0"/></g>{shell(305,452,.62)}
<!-- agua detrás -->
<g filter="url(#blot)" opacity=".6"><path d="M10 596C120 572 220 600 310 588S500 570 600 592V805H10Z" fill="#b6d6e2"/></g>
<g filter="url(#brush)" fill="none" stroke-linecap="round">
  <path d="M36 596C130 580 230 604 320 592S480 578 574 594" stroke="#9cc8d5" stroke-width="16" opacity=".45"/>
  <path d="M60 720C170 710 280 730 400 718S520 712 560 722" stroke="#79afc3" stroke-width="16" opacity=".32"/>
  <path d="M120 770C220 764 330 778 470 768" stroke="#79afc3" stroke-width="10" opacity=".28"/>
</g>
{jelly(70,712,1.15,"#f4bfd8","#e7a0c4")}{jelly(546,700,1,"#d9c8f4","#b9a2e6")}{jelly(430,752,.75,"#f8cfb8","#eeab8f")}
{bubbles([(80,640,5),(92,620,3),(530,610,6),(545,585,3.5),(300,560,3),(160,760,4),(470,770,3)])}
<!-- ballenas (estilo de la foto) -->
<g transform="translate(8 452) scale(.27)">{W.spout()}{W.whale("#7fa8d9","#4f78b4",extra=W.GLASSES)}</g>
<g transform="translate(602 462) scale(-.25 .25)">{W.spout()}{W.whale("#9cbde6","#6a91c8",extra=W.LASHES+W.BOW)}</g>
<g transform="translate(214 622) scale(.15)">{W.whale("#b3d0ee","#7ca2d2",extra=W.HAT)}</g>
<!-- olas por delante: las ballenas quedan dentro del agua -->
<g filter="url(#brush)" fill="none" stroke-linecap="round">
  <path d="M20 640C120 624 220 650 318 636S500 622 590 640" stroke="#8cc0d2" stroke-width="26" opacity=".5"/>
  <path d="M40 668C140 658 260 680 380 668S520 662 580 670" stroke="#6fa9c0" stroke-width="14" opacity=".35"/>
</g>
<g filter="url(#ink)" fill="none" stroke="#3f7591" stroke-width="1.6" stroke-linecap="round" opacity=".75"><path d="M60 628q14-8 28 0t28 0"/><path d="M470 640q14-8 28 0t28 0"/><path d="M240 720q12-7 24 0t24 0"/><path d="M400 752q12-7 24 0t24 0"/></g>
<!-- arena y detalles -->
<g filter="url(#blot)" opacity=".6"><path d="M0 858C120 842 240 866 360 854S520 846 610 860V910H0Z" fill="#ecd9b6"/></g>
{seaweed(40,1,.85)}{seaweed(576,-1,.8)}{seaweed(110,1,.5)}
{crab(150,872,.95)}{crab(468,880,.8,-1)}
{star(395,880,.32,-14)}{star(262,890,.22,20,"#f2b38e")}{star(536,872,.24,8,"#e89a7a")}
{shell(214,884,1)}{shell(330,890,.8,"#f5d3c2")}
<text x="305" y="818" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="36" fill="#24414f">Un pequeño marinero está por llegar</text>
</svg></body></html>'''
open(os.path.join(HERE,'atril_acuarela.html'),'w').write(html); print('ok')
