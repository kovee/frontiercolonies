import random, sys

random.seed(7)
W, H = 1536, 1024
FONT = "Avenir Next, Helvetica Neue, Arial, sans-serif"
GOLD = "#e2ad4a"
GOLD2 = "#f6d48a"
VIO = "#a46bff"
VIO2 = "#d7b8ff"
TXT = "#e9e2d6"
DIM = "#b8ab98"

out = []
a = out.append


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=14, fill=TXT, weight=500, anchor="start", ls=0, italic=False):
    st = ' font-style="italic"' if italic else ""
    a(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" '
      f'font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{ls}"{st}>{esc(s)}</text>')


def panel(x, y, w, h, title=None):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#panelbg)" '
      f'stroke="{GOLD}" stroke-opacity=".55" stroke-width="1.4" filter="url(#softglow)"/>')
    a(f'<rect x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" rx="7" fill="none" '
      f'stroke="{GOLD}" stroke-opacity=".15"/>')
    if title:
        text(x + 20, y + 32, title, 19, GOLD2, 700, ls=1.5)
        a(f'<line x1="{x+20}" y1="{y+42}" x2="{x+w-20}" y2="{y+42}" stroke="{GOLD}" stroke-opacity=".35"/>')
        a(f'<path d="M{x+w-34} {y+14} l12 0 l0 12" fill="none" stroke="{GOLD}" stroke-opacity=".7"/>')


def stars(x, y, w, h, n, maxr=1.3):
    for _ in range(n):
        sx, sy = x + random.random() * w, y + random.random() * h
        r = random.random() * maxr + 0.3
        o = random.random() * 0.7 + 0.2
        a(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{r:.2f}" fill="#fff" opacity="{o:.2f}"/>')


# ---------------------------------------------------------------- dvergar figure (300x340 local)
FIG = f'''
<symbol id="dv" viewBox="0 0 300 340" overflow="visible">
  <!-- hammer handle (behind gauntlet) -->
  <rect x="246" y="236" width="11" height="66" rx="3" fill="#3b2a1d"/>
  <rect x="246" y="258" width="11" height="4" fill="{GOLD}"/>
  <rect x="246" y="276" width="11" height="4" fill="{GOLD}"/>
  <!-- hammer head -->
  <rect x="222" y="296" width="60" height="40" rx="5" fill="url(#steel)" stroke="#1b1d22" stroke-width="2"/>
  <rect x="222" y="304" width="60" height="5" fill="{GOLD}" opacity=".8"/>
  <rect x="222" y="323" width="60" height="5" fill="{GOLD}" opacity=".8"/>
  <circle cx="252" cy="316" r="9" fill="#0a0612" stroke="{VIO}" stroke-width="3" filter="url(#vglow)"/>
  <!-- legs -->
  <path d="M95 258 L92 318 L134 318 L138 258 Z" fill="#33363f"/>
  <path d="M162 258 L166 318 L208 318 L205 258 Z" fill="#33363f"/>
  <rect x="96" y="282" width="36" height="18" rx="5" fill="url(#bronze)" stroke="#5a3a17"/>
  <rect x="168" y="282" width="36" height="18" rx="5" fill="url(#bronze)" stroke="#5a3a17"/>
  <!-- boots -->
  <path d="M80 312 h60 v14 q0 10 -10 10 h-52 q-8 0 -8 -10 Z" fill="#24262c"/>
  <path d="M160 312 h60 v14 q0 10 -8 10 h-52 q-10 0 -10 -10 Z" fill="#24262c"/>
  <line x1="84" y1="330" x2="134" y2="330" stroke="{VIO}" stroke-width="2.5" filter="url(#vglow)"/>
  <line x1="166" y1="330" x2="216" y2="330" stroke="{VIO}" stroke-width="2.5" filter="url(#vglow)"/>
  <!-- arms -->
  <path d="M46 135 Q32 190 42 240 L82 240 Q86 190 96 140 Z" fill="#6b4a30" stroke="#3a2516" stroke-width="2"/>
  <path d="M254 135 Q268 190 258 240 L218 240 Q214 190 204 140 Z" fill="#6b4a30" stroke="#3a2516" stroke-width="2"/>
  <path d="M44 180 Q60 172 86 182" stroke="#5a3a17" stroke-width="6" fill="none"/>
  <path d="M256 180 Q240 172 214 182" stroke="#5a3a17" stroke-width="6" fill="none"/>
  <!-- torso -->
  <path d="M68 126 L232 126 L220 260 L80 260 Z" fill="#3a3e4a"/>
  <path d="M88 138 L212 138 L202 232 L150 250 L98 232 Z" fill="url(#bronze)" stroke="#5a3a17" stroke-width="2"/>
  <path d="M104 150 L196 150 L188 224 L150 238 L112 224 Z" fill="none" stroke="#fbe3a6" stroke-opacity=".35"/>
  <path d="M118 236 l-8 -14 M182 236 l8 -14 M150 138 v8" stroke="#5a3a17" stroke-width="2"/>
  <!-- graviton core -->
  <circle cx="150" cy="210" r="22" fill="none" stroke="{VIO}" stroke-width="4" filter="url(#vglow)"/>
  <circle cx="150" cy="210" r="16" fill="#06030c"/>
  <circle cx="150" cy="210" r="16" fill="none" stroke="{VIO2}" stroke-width="1.5" stroke-dasharray="3 3"/>
  <circle cx="150" cy="210" r="5" fill="{VIO2}" opacity=".85" filter="url(#vglow)"/>
  <!-- belt -->
  <rect x="80" y="248" width="140" height="18" rx="3" fill="#4f3220"/>
  <rect x="139" y="246" width="22" height="22" rx="3" fill="url(#bronze)" stroke="#5a3a17"/>
  <rect x="92" y="252" width="20" height="22" rx="3" fill="#3d2718"/>
  <rect x="188" y="252" width="20" height="22" rx="3" fill="#3d2718"/>
  <!-- gauntlets -->
  <rect x="34" y="230" width="54" height="44" rx="13" fill="url(#steel)" stroke="#1b1d22" stroke-width="2"/>
  <path d="M40 240 h42" stroke="{GOLD}" stroke-width="3"/><path d="M48 258 v14 M58 258 v16 M68 258 v16 M78 258 v14" stroke="#1b1d22" stroke-width="2.5"/>
  <rect x="222" y="224" width="54" height="44" rx="13" fill="url(#steel)" stroke="#1b1d22" stroke-width="2"/>
  <path d="M228 234 h42" stroke="{GOLD}" stroke-width="3"/><path d="M236 252 v14 M246 252 v16 M256 252 v16 M266 252 v14" stroke="#1b1d22" stroke-width="2.5"/>
  <circle cx="61" cy="246" r="4" fill="{VIO}" filter="url(#vglow)"/>
  <circle cx="249" cy="240" r="4" fill="{VIO}" filter="url(#vglow)"/>
  <!-- pauldrons -->
  <path d="M36 152 Q34 110 80 106 L120 116 Q104 140 96 162 Z" fill="url(#bronze)" stroke="#5a3a17" stroke-width="2"/>
  <path d="M264 152 Q266 110 220 106 L180 116 Q196 140 204 162 Z" fill="url(#bronze)" stroke="#5a3a17" stroke-width="2"/>
  <path d="M44 140 Q50 118 82 114" stroke="#fbe3a6" stroke-opacity=".5" fill="none" stroke-width="2"/>
  <path d="M256 140 Q250 118 218 114" stroke="#fbe3a6" stroke-opacity=".5" fill="none" stroke-width="2"/>
  <!-- gorget -->
  <rect x="116" y="98" width="68" height="30" rx="8" fill="#2c2f37"/>
  <!-- head -->
  <ellipse cx="117" cy="70" rx="7" ry="10" fill="#b97c58"/>
  <ellipse cx="183" cy="70" rx="7" ry="10" fill="#b97c58"/>
  <ellipse cx="150" cy="68" rx="33" ry="37" fill="url(#skin)"/>
  <path d="M115 64 Q116 24 150 22 Q184 24 185 64 Q178 42 150 40 Q122 42 115 64 Z" fill="#7a3a1c"/>
  <path d="M136 24 Q150 4 164 24" fill="#7a3a1c"/>
  <rect x="144" y="6" width="12" height="7" rx="2" fill="{GOLD}"/>
  <path d="M124 58 Q135 50 146 58" stroke="#5e2a12" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M154 58 Q165 50 176 58" stroke="#5e2a12" stroke-width="6" fill="none" stroke-linecap="round"/>
  <circle cx="136" cy="66" r="3" fill="#1c140f"/>
  <circle cx="164" cy="66" r="3" fill="#1c140f"/>
  <circle cx="137" cy="65" r="1" fill="#fff"/>
  <!-- artificer lens -->
  <circle cx="164" cy="66" r="9" fill="#58e1ff" fill-opacity=".22" stroke="{GOLD}" stroke-width="2.5"/>
  <path d="M173 64 L184 60" stroke="{GOLD}" stroke-width="2"/>
  <!-- nose -->
  <path d="M146 66 Q148 80 145 84" stroke="#9a6043" stroke-width="2" fill="none"/>
  <ellipse cx="150" cy="82" rx="8" ry="6" fill="#c2805c"/>
  <!-- beard -->
  <path d="M117 74 Q114 124 132 152 L150 178 L168 152 Q186 124 183 74 Q176 100 150 100 Q124 100 117 74 Z" fill="#8a4322"/>
  <path d="M130 108 Q134 132 144 150 M150 104 V170 M170 108 Q166 132 156 150 M122 98 Q124 120 134 138 M178 98 Q176 120 166 138"
        stroke="#5e2a12" stroke-width="1.6" fill="none" opacity=".8"/>
  <path d="M124 90 Q138 80 150 88 Q162 80 176 90 Q162 98 150 93 Q138 98 124 90 Z" fill="#6e3317"/>
  <path d="M140 150 Q136 168 138 186" stroke="#8a4322" stroke-width="10" fill="none" stroke-linecap="round"/>
  <path d="M160 150 Q164 168 162 186" stroke="#8a4322" stroke-width="10" fill="none" stroke-linecap="round"/>
  <rect x="131" y="166" width="13" height="6" rx="2" fill="{GOLD}"/>
  <rect x="156" y="166" width="13" height="6" rx="2" fill="{GOLD}"/>
  <rect x="132" y="179" width="12" height="5" rx="2" fill="{GOLD}"/>
  <rect x="156" y="179" width="12" height="5" rx="2" fill="{GOLD}"/>
</symbol>'''

HUMAN = '''<g>
  <circle cx="0" cy="13" r="13"/>
  <path d="M-12 30 Q-26 30 -28 44 L-32 100 L-24 102 L-18 56 L-18 104 L-14 180 L-3 180 L0 112 L3 180 L14 180 L18 104 L18 56 L24 102 L32 100 L28 44 Q26 30 12 30 Z"/>
</g>'''

a(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#140f1c"/><stop offset=".55" stop-color="#0c0b12"/><stop offset="1" stop-color="#1a1109"/>
  </linearGradient>
  <linearGradient id="panelbg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1d1824" stop-opacity=".95"/><stop offset="1" stop-color="#110e15" stop-opacity=".95"/>
  </linearGradient>
  <linearGradient id="bronze" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#f1c873"/><stop offset=".45" stop-color="#b47a2e"/><stop offset="1" stop-color="#6d4419"/>
  </linearGradient>
  <linearGradient id="steel" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#8a909c"/><stop offset=".5" stop-color="#555a66"/><stop offset="1" stop-color="#2c2f37"/>
  </linearGradient>
  <radialGradient id="skin" cx=".45" cy=".4" r=".7">
    <stop offset="0" stop-color="#e4aa84"/><stop offset="1" stop-color="#b47652"/>
  </radialGradient>
  <radialGradient id="forge" cx=".5" cy=".85" r=".8">
    <stop offset="0" stop-color="#7a3c10"/><stop offset=".45" stop-color="#2d1530"/><stop offset="1" stop-color="#09070d"/>
  </radialGradient>
  <radialGradient id="core" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#fff1c2"/><stop offset=".35" stop-color="#ff9a2e"/><stop offset="1" stop-color="#ff5a1a" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="planet" cx=".35" cy=".35" r=".75">
    <stop offset="0" stop-color="#7d6a5a"/><stop offset=".7" stop-color="#3b2f2a"/><stop offset="1" stop-color="#1a1414"/>
  </radialGradient>
  <radialGradient id="bubble" cx=".5" cy=".5" r=".5">
    <stop offset=".75" stop-color="{VIO}" stop-opacity="0"/><stop offset=".97" stop-color="{VIO}" stop-opacity=".45"/><stop offset="1" stop-color="{VIO2}" stop-opacity=".9"/>
  </radialGradient>
  <filter id="softglow" x="-5%" y="-5%" width="110%" height="110%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/>
    <feFlood flood-color="{GOLD}" flood-opacity=".18"/><feComposite in2="b" operator="in" result="g"/>
    <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="vglow" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur stdDeviation="2.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="bigglow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="10"/>
  </filter>
  <filter id="sil"><feFlood flood-color="#c9a35a"/><feComposite in2="SourceAlpha" operator="in"/></filter>
  <filter id="shade"><feColorMatrix type="matrix" values=".35 0 0 0 0  0 .3 0 0 0  0 0 .45 0 .02  0 0 0 1 0"/></filter>
  <filter id="grey"><feColorMatrix type="saturate" values=".15"/><feComponentTransfer><feFuncR type="linear" slope=".8"/><feFuncG type="linear" slope=".8"/><feFuncB type="linear" slope=".85"/></feComponentTransfer></filter>
  <clipPath id="heroclip"><rect x="16" y="16" width="584" height="484" rx="10"/></clipPath>
  <clipPath id="envclip"><rect x="30" y="826" width="600" height="168" rx="6"/></clipPath>
  <clipPath id="fortclip"><rect x="1030" y="826" width="476" height="112" rx="6"/></clipPath>
  {FIG}
</defs>''')

# background
a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
stars(0, 0, W, H, 140, 1.0)

# ---------------------------------------------------------------- HERO
a('<g clip-path="url(#heroclip)">')
a('<rect x="16" y="16" width="584" height="484" fill="url(#forge)"/>')
# cavern ceiling + walls
a('<path d="M16 16 H600 V70 L570 110 L548 80 L520 128 L496 74 L470 96 L440 60 L408 104 L380 58 L350 86 L320 50 L292 92 L262 56 L232 98 L204 62 L176 100 L146 54 L118 92 L88 60 L60 118 L38 76 L16 120 Z" fill="#07060a"/>')
a('<path d="M16 120 L48 180 L40 280 L70 340 L56 420 L80 500 H16 Z" fill="#0a080d"/>')
a('<path d="M600 110 L566 190 L578 270 L548 340 L566 430 L540 500 H600 Z" fill="#0a080d"/>')
# underground city lights in the distance
random.seed(3)
for i in range(70):
    bx = 70 + random.random() * 470
    by = 250 + random.random() * 90
    bw = 4 + random.random() * 12
    bh = 10 + random.random() * 60
    a(f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="#1c1219" opacity=".9"/>')
    if random.random() < .6:
        a(f'<rect x="{bx+1:.0f}" y="{by+3:.0f}" width="2" height="2" fill="#ffbe5c" opacity=".8"/>')
# big glowing forge pit
a('<ellipse cx="308" cy="470" rx="260" ry="60" fill="url(#core)" opacity=".55"/>')
# floating graviton lift rings
for cx, cy, r in [(110, 200, 26), (500, 180, 20), (460, 240, 12)]:
    a(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.35:.0f}" fill="none" stroke="{VIO}" stroke-width="2" filter="url(#vglow)" opacity=".8"/>')
# sparks
for i in range(45):
    sx = 60 + random.random() * 500
    sy = 300 + random.random() * 190
    a(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{random.random()*1.6+.4:.1f}" fill="#ffc46b" opacity="{random.random()*.7+.3:.2f}"/>')
# background dvergar
a('<use href="#dv" x="28" y="250" width="160" height="182" filter="url(#shade)" opacity=".9"/>')
a('<use href="#dv" x="430" y="236" width="170" height="193" filter="url(#shade)" opacity=".9"/>')
# hero
a(f'<ellipse cx="318" cy="488" rx="150" ry="16" fill="#000" opacity=".6"/>')
a('<use href="#dv" x="160" y="118" width="330" height="374"/>')
a('</g>')
a(f'<rect x="16" y="16" width="584" height="484" rx="10" fill="none" stroke="{GOLD}" stroke-opacity=".6" stroke-width="1.5"/>')
# title
a('<rect x="16" y="16" width="584" height="96" fill="#000" opacity=".25"/>')
text(40, 70, "THE DVERGAR", 50, GOLD2, 800, ls=3)
text(42, 98, "HIGH-GRAVITY OFFSHOOT OF HUMANITY  ·  MASTER ARTIFICERS", 14, "#d7c3ff", 600, ls=2)
# hammer emblem
a(f'<g transform="translate(548 62)" fill="none" stroke="{GOLD}" stroke-width="2.5">'
  f'<path d="M-6 -24 h12 v40 h-12 Z"/><path d="M-22 -30 h44 v14 h-44 Z" fill="{GOLD}" fill-opacity=".25"/>'
  f'<circle cx="0" cy="-23" r="4" stroke="{VIO2}"/><path d="M-30 22 h60"/></g>')

# ---------------------------------------------------------------- SPECIES OVERVIEW
panel(616, 16, 344, 234, "SPECIES OVERVIEW")
rows = [("Name", "Dvergar"), ("Height", "100 – 120 cm"), ("Weight", "70 – 80 kg"),
        ("Atmosphere", "N₂ / O₂  (~21 % O₂)"), ("Temperature", "0 – 60 °C"),
        ("Pressure", "0.6 – 2 bar"), ("Lifespan", "150 – 200 years")]
for i, (k, v) in enumerate(rows):
    y = 84 + i * 23
    if i % 2 == 0:
        a(f'<rect x="632" y="{y-16}" width="312" height="22" fill="#fff" opacity=".035"/>')
    text(640, y, k, 14, GOLD2, 600)
    text(762, y, v, 14, TXT, 500)

# ---------------------------------------------------------------- KEY TRAITS
panel(976, 16, 284, 234, "KEY TRAITS")
traits = ["Descended from humans after", "  the fall of Atlantis",
          "Evolved on a very high-", "  gravity world: short, stocky",
          "Innate genius for technology", "Reverse-engineer unknown", "  tech in hours",
          "Grumpy, but not xenophobic", "Never colonized other stars"]
y = 80
for i, t in enumerate(traits):
    nxt_cont = i + 1 < len(traits) and traits[i + 1].startswith("  ")
    if not t.startswith("  "):
        a(f'<path d="M994 {y-9} l5 -5 l5 5 l-5 5 Z" fill="{GOLD}"/>')
    text(1012, y, t.strip(), 13.5, TXT)
    y += 17 if nxt_cont else 22

# ---------------------------------------------------------------- SIZE COMPARISON
panel(1276, 16, 244, 234, "SIZE COMPARISON")
ground = 236
# human 175cm -> 162px  => 0.926 px/cm ; dvergar 110cm -> 102px
a(f'<line x1="1296" y1="{ground}" x2="1500" y2="{ground}" stroke="{GOLD}" stroke-opacity=".5"/>')
a(f'<g transform="translate(1450 {ground-162}) scale(0.9)" fill="#6f7686" opacity=".9">{HUMAN}</g>')
a(f'<use href="#dv" x="1318" y="{ground-102}" width="90" height="102" filter="url(#sil)"/>')
for hgt, lbl in [(102, "110 cm"), (162, "175 cm")]:
    yy = ground - hgt
    a(f'<line x1="1300" y1="{yy}" x2="1500" y2="{yy}" stroke="{TXT}" stroke-opacity=".25" stroke-dasharray="3 4"/>')
text(1300, ground - 106, "Dvergar ~110 cm", 11.5, GOLD2, 600)
text(1500, ground - 166, "Human ~175 cm", 11.5, "#aab3c5", 600, anchor="end")

# ---------------------------------------------------------------- ANATOMY
panel(616, 266, 484, 234, "ANATOMY & EQUIPMENT")
a('<use href="#dv" x="768" y="314" width="160" height="182"/>')
fx, fy, s = 768, 314, 160 / 300


def P(px, py):
    return fx + px * s, fy + py * s


callouts = [
    ((150, 30), (650, 330), "Shaved crown, top-knot", "clan ring of bronze", "end"),
    ((164, 66), (650, 380), "Artificer lens", "(caste augment)", "end"),
    ((150, 140), (650, 432), "Braided beard", "rings mark rank", "end"),
    ((88, 200), (650, 480), "Dense bone & muscle", "high-gravity build", "end"),
    ((210, 120), (1084, 330), "Load-bearing pauldrons", "", "start"),
    ((150, 210), (1084, 372), "Graviton core", "powers suit fields", "start"),
    ((249, 316), (1084, 424), "Graviton hammer", "tool first, weapon second", "start"),
    ((190, 330), (1084, 474), "Mag-anchor boots", "", "start"),
]
for (px, py), (lx, ly), t1, t2, side in callouts:
    x0, y0 = P(px, py)
    if side == "end":
        ex = lx + 110
        a(f'<path d="M{x0:.0f} {y0:.0f} L{ex+16} {ly-4} L{ex} {ly-4}" fill="none" stroke="{GOLD}" stroke-opacity=".7"/>')
        a(f'<circle cx="{x0:.0f}" cy="{y0:.0f}" r="2.5" fill="{GOLD2}"/>')
        text(lx - 14, ly - 8 + 6, "", 1)
        text(ex - 4, ly - 8, t1, 12.5, GOLD2, 600, anchor="end")
        if t2:
            text(ex - 4, ly + 8, t2, 11, DIM, anchor="end")
    else:
        sx = lx - 132
        a(f'<path d="M{x0:.0f} {y0:.0f} L{sx-16} {ly-4} L{sx} {ly-4}" fill="none" stroke="{GOLD}" stroke-opacity=".7"/>')
        a(f'<circle cx="{x0:.0f}" cy="{y0:.0f}" r="2.5" fill="{GOLD2}"/>')
        text(sx + 4, ly - 8, t1, 12.5, GOLD2, 600)
        if t2:
            text(sx + 4, ly + 8, t2, 11, DIM)

# ---------------------------------------------------------------- TECHNOLOGY
panel(1116, 266, 404, 234, "TECHNOLOGY")
text(1136, 334, "Kardashev scale", 13, DIM)
text(1500, 334, "≈ 1.8", 13, GOLD2, 700, anchor="end")
a('<rect x="1136" y="342" width="364" height="8" rx="4" fill="#2a2433"/>')
a(f'<rect x="1136" y="342" width="{364*1.8/3:.0f}" height="8" rx="4" fill="url(#bronze)"/>')
text(1136, 364, "…but real capability rivals the Amtar", 11.5, "#d7c3ff", 500, italic=True)
bars = [("Power", "Tier IV · singularity reactors", 0.95),
        ("Shields", "Graviton shields", 0.92),
        ("Graviton tech", "Lifts, anchors, fields", 0.9),
        ("FTL", "Lags behind other races", 0.3)]
for i, (k, d, v) in enumerate(bars):
    y = 386 + i * 28
    text(1136, y, k, 13, TXT, 600)
    text(1136, y + 14, d, 11, DIM)
    a(f'<rect x="1300" y="{y-9}" width="200" height="9" rx="4.5" fill="#2a2433"/>')
    col = VIO if k != "FTL" else "#7d5a3a"
    a(f'<rect x="1300" y="{y-9}" width="{200*v:.0f}" height="9" rx="4.5" fill="{col}" '
      f'{"filter=&quot;url(#vglow)&quot;" if False else ""}/>')

# ---------------------------------------------------------------- CASTES
panel(16, 516, 984, 244, "SOCIETY · THE FIVE CASTES")
castes = [
    ("KING", "Hereditary ruler", "crown", "#f6d48a"),
    ("NOBILITY", "Near-absolute rule", "noble", "#e07a6a"),
    ("ARTIFICERS", "Craftsmen & inventors", "art", "#58e1ff"),
    ("WORKERS", "The great majority", "work", "#f0a640"),
    ("SINNERS", "Convicts · labor or exile", "sin", "#8d8d96"),
]
cw = 984 / 5
for i, (name, desc, kind, col) in enumerate(castes):
    cx = 16 + cw * i + cw / 2
    gx, gy, sc = cx - 60, 566, 120 / 300
    if i > 0:
        a(f'<line x1="{16+cw*i:.0f}" y1="572" x2="{16+cw*i:.0f}" y2="744" stroke="{GOLD}" stroke-opacity=".2"/>')
    a(f'<ellipse cx="{cx:.0f}" cy="{gy+136:.0f}" rx="52" ry="7" fill="{col}" opacity=".18"/>')
    a(f'<g transform="translate({gx:.1f} {gy}) scale({sc:.4f})">')
    if kind in ("crown", "noble"):
        cape = "#3b1f5e" if kind == "crown" else "#6a1c1f"
        a(f'<path d="M62 126 Q30 240 44 338 L256 338 Q270 240 238 126 Z" fill="{cape}"/>')
        a(f'<path d="M62 126 Q30 240 44 338" stroke="{GOLD}" stroke-width="4" fill="none"/>'
          f'<path d="M238 126 Q270 240 256 338" stroke="{GOLD}" stroke-width="4" fill="none"/>')
    flt = ' filter="url(#grey)"' if kind == "sin" else ""
    a(f'<use href="#dv" width="300" height="340"{flt}/>')
    if kind == "crown":
        a(f'<path d="M116 42 L122 8 L136 28 L150 0 L164 28 L178 8 L184 42 Z" fill="url(#bronze)" stroke="#5a3a17" stroke-width="2"/>'
          f'<circle cx="150" cy="30" r="5" fill="{VIO2}" filter="url(#vglow)"/>')
    if kind == "noble":
        a(f'<path d="M116 44 Q150 30 184 44" stroke="{GOLD}" stroke-width="6" fill="none"/>'
          f'<circle cx="150" cy="36" r="5" fill="#e07a6a"/>')
    if kind == "art":
        a(f'<circle cx="250" cy="70" r="16" fill="#1d2430" stroke="#58e1ff" stroke-width="3" filter="url(#vglow)"/>'
          f'<circle cx="250" cy="70" r="5" fill="#58e1ff"/>'
          f'<path d="M232 70 h-12 M268 70 h12" stroke="#58e1ff" stroke-width="3"/>'
          f'<path d="M184 60 L200 56 L206 46" stroke="{GOLD}" stroke-width="3" fill="none"/>'
          f'<circle cx="210" cy="42" r="7" fill="#58e1ff" fill-opacity=".3" stroke="{GOLD}" stroke-width="2.5"/>')
    if kind == "work":
        a(f'<path d="M110 50 Q110 14 150 12 Q190 14 190 50 Z" fill="#d88a2a" stroke="#6d4419" stroke-width="2"/>'
          f'<rect x="104" y="46" width="92" height="8" rx="3" fill="#a86414"/>'
          f'<circle cx="150" cy="28" r="7" fill="#fff4c4" filter="url(#vglow)"/>')
    if kind == "sin":
        a('<rect x="34" y="226" width="54" height="12" fill="#1a1a1e"/><rect x="222" y="220" width="54" height="12" fill="#1a1a1e"/>'
          '<path d="M88 232 Q150 290 222 226" stroke="#55555c" stroke-width="5" stroke-dasharray="9 4" fill="none"/>'
          '<rect x="116" y="100" width="68" height="14" fill="#1a1a1e"/>')
    a('</g>')
    text(cx, 742 - 10, name, 15, col, 800, anchor="middle", ls=2)
    text(cx, 750, desc, 11.5, DIM, 500, anchor="middle")
# hierarchy arrow
a(f'<path d="M40 556 H976" stroke="{GOLD}" stroke-opacity=".0"/>')
text(984, 548, "HIGHEST  →  LOWEST", 10.5, DIM, 600, anchor="end", ls=2)

# ---------------------------------------------------------------- TEMPERAMENT
panel(1016, 516, 504, 244, "TEMPERAMENT & CULTURE")
items = [
    ("Grumpy by default", "They seek no contact with other races. They just want to be left alone."),
    ("Not xenophobic", "Outsiders are tolerated, as long as they keep their distance."),
    ("Homebound", "Few have ever left the home system, even after first contact."),
    ("Exiles abroad", "Those who do leave are often treated as exiles by their own people."),
    ("Territorial nobility", "Nobles hold almost unlimited rights over their assigned territory."),
]
y = 584
for t, d in items:
    a(f'<rect x="1036" y="{y-12}" width="4" height="30" fill="{GOLD}"/>')
    text(1050, y, t, 13.5, GOLD2, 700)
    text(1050, y + 16, d, 11.5, TXT, 400)
    y += 36

# ---------------------------------------------------------------- HOME SYSTEM
panel(16, 776, 984, 232, "THE HOME SYSTEM")
a('<g clip-path="url(#envclip)">')
a('<rect x="30" y="826" width="600" height="168" fill="#07060c"/>')
random.seed(11)
stars(30, 826, 600, 168, 90, 1.1)
# distant sun
a('<circle cx="600" cy="850" r="60" fill="url(#core)" opacity=".7"/>')
# shattered planet
a('<g transform="translate(200 920)">')
a('<circle r="70" fill="url(#core)" opacity=".9" filter="url(#bigglow)"/>')
a('<path d="M-60 -36 L-20 -62 L18 -66 L44 -50 L8 -30 L22 -6 L-14 6 L-4 30 L-40 40 L-66 10 Z" fill="url(#planet)" stroke="#ff8a3a" stroke-width="1.5"/>')
a('<path d="M30 -20 L62 -34 L70 6 L46 34 L20 22 Z" fill="url(#planet)" stroke="#ff8a3a" stroke-width="1.5"/>')
a('<path d="M-30 52 L4 44 L22 60 L-8 74 Z" fill="url(#planet)" stroke="#ff8a3a" stroke-width="1.2"/>')
a('<circle r="12" fill="#fff1c2" opacity=".85" filter="url(#vglow)"/>')
for i in range(40):
    ang = random.random() * 6.283
    import math
    rr = 80 + random.random() * 60
    a(f'<circle cx="{math.cos(ang)*rr*1.6:.0f}" cy="{math.sin(ang)*rr*0.45:.0f}" r="{random.random()*2.4+.5:.1f}" fill="#8a7666"/>')
a('</g>')
# orbital habitats (tori)
for hx, hy, hr in [(390, 870, 18), (470, 940, 14), (330, 968, 10), (560, 905, 22)]:
    a(f'<ellipse cx="{hx}" cy="{hy}" rx="{hr}" ry="{hr*0.4:.1f}" fill="none" stroke="#c9b08a" stroke-width="4"/>'
      f'<ellipse cx="{hx}" cy="{hy}" rx="{hr}" ry="{hr*0.4:.1f}" fill="none" stroke="#ffcf7a" stroke-width="1" stroke-dasharray="2 3"/>'
      f'<line x1="{hx}" y1="{hy-hr*0.4:.1f}" x2="{hx}" y2="{hy+hr*0.4:.1f}" stroke="#c9b08a" stroke-width="2"/>')
# fortress ring arc with stations
a(f'<ellipse cx="200" cy="920" rx="380" ry="120" fill="none" stroke="{VIO}" stroke-opacity=".35" stroke-dasharray="6 6"/>')
for fx_, fy_ in [(520, 846), (575, 960), (90, 1024), (36, 870)]:
    a(f'<g transform="translate({fx_} {fy_})"><circle r="16" fill="url(#bubble)"/>'
      f'<path d="M-7 -4 L0 -9 L7 -4 L7 4 L0 9 L-7 4 Z" fill="#9aa0ad" stroke="#2c2f37"/></g>')
a('</g>')
a(f'<rect x="30" y="826" width="600" height="168" rx="6" fill="none" stroke="{GOLD}" stroke-opacity=".35"/>')
env = [("Shattered homeworld", "Destroyed by a cosmic catastrophe"),
       ("Orbital habitats", "Most of the survivors live in space"),
       ("Underground colonies", "Delved into the other planets of the system"),
       ("No interstellar empire", "Never felt the need to colonize other stars")]
for i, (t, d) in enumerate(env):
    y = 846 + i * 40
    a(f'<circle cx="662" cy="{y-4}" r="9" fill="none" stroke="{GOLD}" stroke-width="1.5"/>'
      f'<circle cx="662" cy="{y-4}" r="3" fill="{GOLD}"/>')
    text(682, y, t, 13.5, GOLD2, 700)
    text(682, y + 16, d, 11.5, TXT)

# ---------------------------------------------------------------- FORTRESS DOCTRINE
panel(1016, 776, 504, 232, "FORTRESS SYSTEM")
a('<g clip-path="url(#fortclip)">')
a('<rect x="1030" y="826" width="476" height="112" fill="#07060c"/>')
random.seed(5)
stars(1030, 826, 476, 112, 50, 1.0)
for i, (sx, sy, ss) in enumerate([(1120, 884, 1.0), (1268, 876, 1.35), (1420, 890, 0.9)]):
    a(f'<g transform="translate({sx} {sy}) scale({ss})">')
    a(f'<ellipse rx="58" ry="40" fill="url(#bubble)"/>')
    a('<path d="M-34 0 L-18 -16 L18 -16 L34 0 L18 16 L-18 16 Z" fill="#5d626e" stroke="#1b1d22" stroke-width="2"/>')
    a('<path d="M-46 -3 h12 v6 h-12 Z M34 -3 h12 v6 h-12 Z M-4 -28 h8 v12 h-8 Z M-4 16 h8 v12 h-8 Z" fill="#8a909c"/>')
    a(f'<circle r="6" fill="#06030c" stroke="{VIO2}" stroke-width="2" filter="url(#vglow)"/>')
    a(f'<path d="M-18 -16 L18 -16" stroke="{GOLD}" stroke-width="2"/>')
    a('</g>')
# incoming fleet, tiny
for i in range(6):
    a(f'<path d="M{1040+i*7} {846+i*12} l10 3 l-10 3 Z" fill="#9aa0ad" opacity=".6"/>')
a('</g>')
a(f'<rect x="1030" y="826" width="476" height="112" rx="6" fill="none" stroke="{GOLD}" stroke-opacity=".35"/>')
text(1036, 962, "A dozen space fortresses seal the entrance to the system.", 12.5, TXT)
text(1036, 980, "Even the smallest colony could withstand whole battleship", 12.5, TXT)
text(1036, 998, "fleets. Perhaps only the Amtar could break through.", 12.5, TXT)

a('</svg>')

open(sys.argv[1], "w").write("\n".join(out))
