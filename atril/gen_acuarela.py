import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import whales2 as W2
BODY='M22 92c0-38 36-56 80-54 46 2 74 24 82 54 4 16-10 30-40 34-36 5-84 4-104-6C28 116 22 104 22 92z'
TAIL='M178 88c16-14 30-30 46-30-7 12-8 23 0 37-16 3-32-1-46-7z'
BELLY='M32 106c20 14 62 20 102 16 22-2 40-8 46-20-8 20-30 28-62 30-40 2-72-8-86-26z'
FIN='M98 114q18 26 42 12-16-2-24-18z'
OUT='M26 96c-2-36 34-56 78-56 44 1 72 22 80 50M184 94c-6 16-22 26-44 30-36 5-80 4-100-6M180 86c14-14 28-28 44-28-6 12-7 22 1 36-14 2-28-2-42-8'
def whale(t, c1, c2, extra=''):
    return f'''<g transform="{t}">
  <g filter="url(#wc)"><path d="{BODY}" fill="{c1}" opacity=".7"/><path d="{TAIL}" fill="{c1}" opacity=".7"/>
  <path d="{BODY}" fill="none" stroke="{c2}" stroke-width="2.6" opacity=".55"/><path d="{TAIL}" fill="none" stroke="{c2}" stroke-width="2.2" opacity=".55"/></g>
  <g filter="url(#wc2)"><path d="M44 70c20-22 74-30 118-12 12 6 20 14 24 24" fill="none" stroke="{c2}" stroke-width="16" opacity=".32" stroke-linecap="round"/>
  <ellipse cx="88" cy="60" rx="20" ry="6" fill="#ffffff" opacity=".35"/></g>
  <g filter="url(#wc)"><path d="{BELLY}" fill="#fdfaf3" opacity=".85"/><path d="{FIN}" fill="{c2}" opacity=".45"/></g>
  <g filter="url(#ink)" fill="none" stroke="#24414f" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" opacity=".85">
    <path d="{OUT}"/><path d="M40 106c26 16 74 20 118 12" stroke-width="1.2" opacity=".6"/>
    <path d="M38 101q10 6 21 2"/><path d="M110 122q12 2 20-4" stroke-width="1.2"/>
  </g>
  <circle cx="58" cy="82" r="3.6" fill="#1f3743"/>
  <g filter="url(#wc2)"><ellipse cx="49" cy="95" rx="8" ry="4.2" fill="#e9978a" opacity=".55"/></g>
  {extra}
</g>'''
SP='<g filter="url(#ink)" fill="none" stroke="#5f8fa3" stroke-width="1.6" stroke-linecap="round" opacity=".8"><path d="M92 38c-2-13-9-20-18-24"/><path d="M93 37c0-13 1-21-1-28"/><path d="M94 38c4-12 10-18 19-21"/></g><g fill="#7fb3c4" opacity=".7"><circle cx="72" cy="12" r="2"/><circle cx="92" cy="6" r="2.2"/><circle cx="114" cy="15" r="1.8"/></g>'
GL='<g filter="url(#ink)" fill="none" stroke="#1f3743" stroke-width="1.8"><circle cx="58" cy="81" r="10.5"/><circle cx="34" cy="83" r="9"/><path d="M47 79q-1.5-2.6-3 0M68.5 78 92 71"/></g><circle cx="34" cy="84" r="3.2" fill="#1f3743"/>'
BOW='<g transform="translate(104 43) rotate(-12)" filter="url(#wc)"><path d="M0 0-17-11q-4 11 0 22z" fill="#d9775f" opacity=".8"/><path d="M0 0 17-11q4 11 0 22z" fill="#d9775f" opacity=".8"/><circle r="4.5" fill="#c25f48"/></g><g filter="url(#ink)" stroke="#1f3743" stroke-width="1.5" stroke-linecap="round"><path d="M51 75l-3-4.5M56 73l-1-5M61 74l3-4"/></g>'
HAT='<g filter="url(#ink)"><path d="M72 45c4-16 36-16 42 0z" fill="#fdfaf3" stroke="#1f3743" stroke-width="2.6"/><path d="M67 47h52" stroke="#4f86a0" stroke-width="6" stroke-linecap="round"/></g>'
def seaweed(x, flip=1, s=1):
    return f'''<g transform="translate({x} 910) scale({flip*s} {s})" filter="url(#wc)">
 <path d="M0 0C-8-40 14-70 2-110S18-170 6-220" fill="none" stroke="#6fa38e" stroke-width="10" stroke-linecap="round" opacity=".62"/>
 <path d="M22 0c10-34-10-58 4-92s-6-56 6-86" fill="none" stroke="#9cc3b0" stroke-width="7" stroke-linecap="round" opacity=".55"/>
 <path d="M-20 0c-6-24 8-40-2-64" fill="none" stroke="#6e9f8c" stroke-width="6" stroke-linecap="round" opacity=".5"/>
 <g fill="#8cb9a6" opacity=".5"><ellipse cx="10" cy="-140" rx="9" ry="4" transform="rotate(-30 10 -140)"/><ellipse cx="-6" cy="-80" rx="9" ry="4" transform="rotate(25 -6 -80)"/><ellipse cx="30" cy="-60" rx="7" ry="3.4" transform="rotate(-25 30 -60)"/></g>
</g>'''
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Atril acuarela</title>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&display=swap" rel="stylesheet">
<style>@page {{ size: 610mm 910mm; margin: 0; }} *{{margin:0;padding:0}} html,body{{width:610mm;height:910mm;background:#fbf8f1}} svg{{display:block;width:610mm;height:910mm}}</style></head><body>
<svg viewBox="0 0 610 910" xmlns="http://www.w3.org/2000/svg">
<defs>
 <filter id="wc" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="7" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feGaussianBlur in="d" stdDeviation=".45" result="b"/>
  <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="11" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.1 1.3" result="ga"/>
  <feComposite in="b" in2="ga" operator="in"/>
 </filter>
 <filter id="wc2" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/><feGaussianBlur stdDeviation="1.6"/></filter>
 <filter id="brush" x="-20%" y="-60%" width="140%" height="220%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency=".03 .09" numOctaves="4" seed="4" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="12" xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feGaussianBlur in="d" stdDeviation=".7" result="b"/>
  <feTurbulence type="fractalNoise" baseFrequency=".7 .25" numOctaves="2" seed="12" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.3 1.35" result="ga"/>
  <feComposite in="b" in2="ga" operator="in"/>
 </filter>
 <filter id="ink" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".25" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.1"/></filter>
 <filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="2"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .40  0 0 0 0 .33  0 0 0 .16 0"/></filter>
 <filter id="blot" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="3" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="40"/><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<rect width="610" height="910" fill="#fbf8f1"/>
<rect width="610" height="910" filter="url(#paper)"/>

<!-- lavados suaves de fondo -->
<g filter="url(#blot)" opacity=".42">
  <ellipse cx="305" cy="560" rx="235" ry="120" fill="#f3d9c4"/>
  <ellipse cx="300" cy="690" rx="285" ry="95" fill="#bcd9de"/>
</g>

<!-- texto -->
<text x="305" y="112" text-anchor="middle" font-family="Cormorant Garamond, serif" font-weight="600" font-size="27" letter-spacing="11" fill="#2b4a59">BIENVENIDOS</text>
<text x="305" y="152" text-anchor="middle" font-family="Cormorant Garamond, serif" font-style="italic" font-weight="500" font-size="25" fill="#4a6a78">al baby shower de</text>
<text x="300" y="252" text-anchor="middle" font-family="Dancing Script, cursive" font-weight="600" font-size="122" fill="#24414f" transform="rotate(-3 300 252)">Eduardo</text>
<text x="318" y="356" text-anchor="middle" font-family="Dancing Script, cursive" font-weight="600" font-size="122" fill="#24414f" transform="rotate(-3 318 356)">Alfonso</text>
<text x="305" y="440" text-anchor="middle" font-family="Cormorant Garamond, serif" font-weight="600" font-size="17" letter-spacing="8" fill="#4a6a78">ALARCÓN BOLADOS</text>
<g filter="url(#ink)" fill="none" stroke="#c98d6e" stroke-width="1.4" stroke-linecap="round" opacity=".9"><path d="M248 460q14-8 28 0t28 0 28 0 28 0"/></g>

<!-- agua -->
<g filter="url(#brush)" fill="none" stroke-linecap="round">
  <path d="M58 662C140 648 230 674 320 662S470 650 552 664" stroke="#9cc8d5" stroke-width="30" opacity=".5"/>
  <path d="M84 694C170 684 280 708 390 696S500 688 530 698" stroke="#79afc3" stroke-width="22" opacity=".45"/>
  <path d="M130 724C220 716 320 734 430 722" stroke="#5f98b0" stroke-width="13" opacity=".38"/>
  <path d="M470 724C500 720 520 726 540 722" stroke="#79afc3" stroke-width="9" opacity=".35"/>
  <path d="M70 726C90 722 104 728 118 724" stroke="#79afc3" stroke-width="8" opacity=".3"/>
</g>

{"<g transform='translate(316 478) scale(-1.04 1.04)'>" + W2.SPOUT + W2.cute("#4c8db0", "#2f6888", W2.GLASSES, True) + "</g>"}
{"<g transform='translate(318 502) scale(.95)'>" + W2.SPOUT + W2.cute("#78afcd", "#4f89a8", W2.BOW) + "</g>"}
{"<g transform='translate(228 624) scale(.56)'>" + W2.cute("#98cbdf", "#5f9fb8", W2.HAT) + "</g>"}

<g filter="url(#ink)" fill="none" stroke="#3f7591" stroke-width="1.5" stroke-linecap="round" opacity=".7">
  <path d="M92 676q14-8 28 0t28 0"/><path d="M420 700q14-8 28 0t28 0"/><path d="M250 728q12-7 24 0t24 0"/>
</g>
<g filter="url(#ink)" fill="none" stroke="#6b97aa" stroke-width="1.1" opacity=".7"><circle cx="520" cy="560" r="5"/><circle cx="534" cy="540" r="3"/><circle cx="96" cy="580" r="4"/><circle cx="84" cy="562" r="2.4"/></g>

{seaweed(48, 1, 1)}{seaweed(566, -1, .9)}{seaweed(120, 1, .55)}

<!-- conchas y estrella -->
<g transform="translate(440 868) rotate(-12)" filter="url(#wc)"><path d="M0-17 5-6 17-5 8 3 11 15 0 8-11 15-8 3-17-5-5-6z" fill="#e8a47f" opacity=".75"/></g>
<g transform="translate(196 876)" filter="url(#wc)"><path d="M-14 6C-14-10 14-10 14 6Z" fill="#f2cbb7" opacity=".85"/></g>
<g transform="translate(196 876)" filter="url(#ink)" stroke="#b9826a" stroke-width="1" fill="none"><path d="M0 6V-6M0 6-7-4M0 6 7-4"/></g>

<text x="305" y="812" text-anchor="middle" font-family="Cormorant Garamond, serif" font-style="italic" font-weight="500" font-size="30" fill="#2b4a59">9 de enero, 2027</text>
<text x="305" y="842" text-anchor="middle" font-family="Cormorant Garamond, serif" font-weight="600" font-size="13" letter-spacing="6" fill="#6a8794">UN PEQUEÑO MARINERO ESTÁ POR LLEGAR</text>
</svg></body></html>'''
open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'atril_acuarela.html'),'w').write(html); print('ok')
