# Ballena tierna, mirando a la izquierda. Coordenadas locales aprox 0..250 x 0..135
BODY='M16 86C12 48 50 24 98 24C144 24 172 46 188 72C195 84 203 83 207 72L211 60C216 66 217 82 209 96C198 114 168 126 118 127C66 128 20 118 16 86Z'
FLUKE_A='M212 62C206 44 190 36 174 38C188 44 198 52 206 66Z'
FLUKE_B='M212 62C216 42 230 32 248 34C236 42 226 52 216 68Z'
BELLY='M24 98C44 120 104 128 158 116C150 124 124 129 92 128C58 126 32 116 24 98Z'
GROOVES='M40 108Q92 122 146 113M52 116Q94 125 132 120'
FLIP='M92 108C94 128 112 138 128 128C116 125 106 116 102 106Z'
OUTLINE='M18 88C14 50 50 26 98 26C142 26 170 47 186 72M207 72L211 60M210 96C198 114 168 125 118 126C68 127 26 118 18 92M174 38C190 36 206 44 212 62C216 42 232 32 248 34'
def cute(c1, c2, extra='', two_eyes=False):
    eyes = ('<circle cx="62" cy="72" r="8.2" fill="#1f3743"/><circle cx="59" cy="68.6" r="3" fill="#fff"/><circle cx="65" cy="75.5" r="1.3" fill="#fff"/>'
            + ('<circle cx="37" cy="75" r="5.6" fill="#1f3743"/><circle cx="35" cy="72.6" r="2" fill="#fff"/>' if two_eyes else ''))
    return f'''<g filter="url(#wc)"><path d="{BODY}" fill="{c1}" opacity=".72"/><path d="{FLUKE_A}" fill="{c1}" opacity=".72"/><path d="{FLUKE_B}" fill="{c1}" opacity=".72"/>
  <path d="{BODY}" fill="none" stroke="{c2}" stroke-width="2.6" opacity=".5"/></g>
  <g filter="url(#wc2)"><path d="M40 60C60 34 120 28 160 48" fill="none" stroke="{c2}" stroke-width="18" opacity=".3" stroke-linecap="round"/><ellipse cx="86" cy="44" rx="22" ry="7" fill="#fff" opacity=".38"/></g>
  <g filter="url(#wc2)"><path d="{BELLY}" fill="#ffffff" opacity=".95"/></g><g filter="url(#wc)"><path d="{BELLY}" fill="#fbf7ee" opacity=".9"/><path d="{FLIP}" fill="{c2}" opacity=".8"/></g>
  <g filter="url(#ink)" fill="none" stroke="#24414f" stroke-linecap="round" stroke-linejoin="round">
    <path d="{OUTLINE}" stroke-width="1.8" opacity=".8"/>
    <path d="{GROOVES}" stroke-width="1.2" opacity=".55"/><path d="M92 108C94 128 112 138 128 128" stroke-width="1.4" opacity=".7"/>
    <path d="M30 92q11 9 25 3" stroke-width="2" opacity=".9"/>
    <path d="M100 110c4 14 14 20 24 18" stroke-width="1.3" opacity=".6"/>
  </g>
  {eyes}
  <g filter="url(#wc2)"><ellipse cx="54" cy="91" rx="10" ry="5.6" fill="#ef9282" opacity=".75"/></g>
  {extra}'''
SPOUT='<g filter="url(#ink)" fill="none" stroke="#6f9fb2" stroke-width="1.7" stroke-linecap="round" opacity=".85"><path d="M80 24c-3-14-11-21-21-25"/><path d="M82 23c0-14 1-22-1-30"/><path d="M84 24c4-13 11-20 21-23"/></g><g fill="#8fbccb" opacity=".75"><circle cx="57" cy="-4" r="2.4"/><circle cx="81" cy="-10" r="2.6"/><circle cx="107" cy="-2" r="2.2"/></g>'
GLASSES='<g filter="url(#ink)" fill="rgba(255,255,255,.18)" stroke="#1f3743" stroke-width="2.2"><circle cx="62" cy="72" r="12"/><circle cx="37" cy="75" r="10"/></g><g filter="url(#ink)" fill="none" stroke="#1f3743" stroke-width="2.2" stroke-linecap="round"><path d="M50 71q-1.5-3-3 0M74 70l22-7"/></g>'
BOW='<g transform="translate(100 27) rotate(-14) scale(.72)" filter="url(#wc)"><path d="M0 0-19-12q-5 12 0 24z" fill="#e07f66" opacity=".9"/><path d="M0 0 19-12q5 12 0 24z" fill="#e07f66" opacity=".9"/><circle r="5" fill="#c9634b"/></g><g transform="translate(100 27) rotate(-14) scale(.72)" filter="url(#ink)" fill="none" stroke="#a9503c" stroke-width="1.4"><path d="M0 0-19-12q-5 12 0 24zM0 0 19-12q5 12 0 24z"/></g><g filter="url(#ink)" stroke="#1f3743" stroke-width="1.6" stroke-linecap="round"><path d="M54 63l-3.5-5M61 61l-.5-6.5M68 62l3.5-5"/></g>'
HAT='<g filter="url(#ink)"><path d="M62 30c4-17 38-18 44-1z" fill="#fdfaf3" stroke="#1f3743" stroke-width="2.4"/><path d="M57 31h54" stroke="#4f86a0" stroke-width="6.5" stroke-linecap="round"/></g>'
