# Ballena basada en la foto de referencia, mirando a la derecha. Coordenadas en px de la foto (~1086x790).
BODY='M300 430C360 472 425 470 470 420C540 330 640 240 790 240C920 240 1000 332 995 470C990 590 880 652 740 666C620 678 520 670 450 630C382 590 330 522 300 430Z'
FLUKE_L='M302 436C250 384 180 342 85 335C112 402 182 444 262 448Z'
FLUKE_R='M302 436C286 356 288 284 312 240C352 282 366 364 336 444Z'
BELLY='M342 546C424 642 602 700 760 692C880 684 968 604 993 514C930 560 852 586 760 592C620 602 462 592 342 546Z'
GROOVES='M420 600C560 650 740 662 900 612M476 640C604 682 762 684 884 648M566 672C664 694 764 694 842 676'
FIN='M556 640C540 700 522 742 498 764C562 764 622 724 642 652Z'
SPOTS=[(655,285,30,18,-20),(586,326,22,14,-15),(626,330,12,9,0),(536,380,14,9,-10)]
DROP='M0 -34C16 -12 20 6 0 20C-20 6 -16 -12 0 -34Z'
def spout(c='#9cc2ea', c2='#5f8cc4'):
    stem='M746 250C740 212 744 180 757 146C770 180 774 212 769 250Z'
    arcL='M752 176C718 126 672 110 630 134C672 128 708 150 738 198Z'
    arcR='M763 176C796 124 842 110 884 134C842 128 808 150 778 198Z'
    drop=lambda x,y,s,r=0: f'<path d="M0 -34C16 -12 20 6 0 20C-20 6 -16 -12 0 -34Z" transform="translate({x} {y}) rotate({r}) scale({s})"/>'
    fill=f'<g fill="{c}">'+f'<path d="{stem}"/><path d="{arcL}"/><path d="{arcR}"/>'+drop(757,128,1.05)+drop(640,160,.8,-150)+drop(878,162,.8,150)+'</g>'
    return ('<g transform="translate(757 250) scale(1.4) translate(-757 -250)">' + f'<g filter="url(#wc)" opacity=".95">{fill}</g>'
            f'<g filter="url(#ink)" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".7"><path d="{stem}"/><path d="{arcL}"/><path d="{arcR}"/></g>'
            f'<g filter="url(#ink)" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity=".85"><path d="M755 236C752 210 753 186 758 166"/><path d="M700 140C680 138 664 142 654 148"/><path d="M812 140C832 138 850 142 862 150"/></g>'
            f'<g fill="{c}" opacity=".75"><circle cx="700" cy="104" r="7"/><circle cx="820" cy="98" r="6"/><circle cx="612" cy="196" r="5"/><circle cx="904" cy="200" r="5"/></g></g>')
def whale(c1, c2, belly='#d6e5f5', extra='', eye=True):
    spots=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({r} {x} {y})"/>' for x,y,a,b,r in SPOTS)
    e=('<circle cx="770" cy="440" r="34" fill="#fff"/><circle cx="779" cy="441" r="22" fill="#2b2230"/><circle cx="770" cy="430" r="7.5" fill="#fff"/><circle cx="786" cy="452" r="3" fill="#fff"/>' if eye else '')
    return f'''<g filter="url(#wc)">
  <path d="{FLUKE_L}" fill="{c1}"/><path d="{FLUKE_R}" fill="{c1}"/>
  <path d="{BODY}" fill="{c1}"/><path d="{BODY}" fill="none" stroke="{c2}" stroke-width="7" opacity=".45"/>
  <path d="{FLUKE_L}" fill="none" stroke="{c2}" stroke-width="6" opacity=".4"/><path d="{FLUKE_R}" fill="none" stroke="{c2}" stroke-width="6" opacity=".4"/>
</g>
<g filter="url(#wc2)"><path d="M520 360C600 280 720 250 830 262" fill="none" stroke="{c2}" stroke-width="44" opacity=".25" stroke-linecap="round"/><ellipse cx="840" cy="300" rx="70" ry="22" fill="#fff" opacity=".3"/></g>
<g filter="url(#wc)"><path d="{BELLY}" fill="{belly}" opacity=".95"/><path d="{FIN}" fill="{c1}" opacity=".95"/><path d="{FIN}" fill="none" stroke="{c2}" stroke-width="6" opacity=".45"/></g>
<g filter="url(#wc)" fill="{c2}" opacity=".85">{spots}</g>
<g filter="url(#ink)" fill="none" stroke="{c2}" stroke-linecap="round" opacity=".75"><path d="{GROOVES}" stroke-width="5"/></g>
<g filter="url(#ink)" fill="none" stroke="#3b5f8f" stroke-width="5" stroke-linejoin="round" opacity=".55"><path d="{BODY}"/><path d="{FLUKE_L}"/><path d="{FLUKE_R}"/><path d="{FIN}"/></g><g filter="url(#ink)" fill="none" stroke="#2b2230" stroke-linecap="round"><path d="M752 516C800 562 902 564 993 515" stroke-width="7"/></g>
{e}
<g filter="url(#wc2)"><ellipse cx="760" cy="520" rx="26" ry="13" fill="#f19c8f" opacity=".55"/></g>
{extra}'''
GLASSES=('<g filter="url(#ink)" fill="rgba(255,255,255,.15)" stroke="#2b2230" stroke-width="7"><circle cx="772" cy="440" r="50"/></g>'
         '<g filter="url(#ink)" fill="none" stroke="#2b2230" stroke-width="7" stroke-linecap="round"><path d="M822 432C860 426 900 428 960 438M722 428C680 410 640 396 600 392"/></g>')
LASHES='<g filter="url(#ink)" stroke="#2b2230" stroke-width="7" stroke-linecap="round"><path d="M748 404l-12-20M772 398l0-22M796 404l12-20"/></g>'
BOW=('<g transform="translate(862 272) rotate(24) scale(2.4)" filter="url(#wc)"><path d="M0 0-19-12q-5 12 0 24z" fill="#e07f66"/><path d="M0 0 19-12q5 12 0 24z" fill="#e07f66"/><circle r="5.5" fill="#c9634b"/></g>')
HAT=('<g filter="url(#ink)"><path d="M700 252C712 190 856 186 872 246z" fill="#fdfaf3" stroke="#2b2230" stroke-width="7"/><path d="M684 252h206" stroke="#4f86a0" stroke-width="22" stroke-linecap="round"/></g>')
