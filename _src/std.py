# STD Guadalupe & Luis Alberto: parte del STD de Nubia (base neidy-y-cesar / 155)
# datos + plata/azul marino + countdown estilo plantilla 98 (xv-paola-yamelly)
import io, re, sys
P = r'C:/Users/aleja/save-the-date-guadalupe-y-luis/index.html'
s = io.open(P, encoding='utf-8').read()

def rep(o, n, c=1):
    global s
    k = s.count(o)
    if k != c: sys.exit('ERR %d %r' % (k, o[:90]))
    s = s.replace(o, n)

def cut(a_mark, b_mark, new=''):
    global s
    a = s.find(a_mark); assert a >= 0, a_mark
    b = s.find(b_mark, a); assert b >= 0, b_mark
    s = s[:a] + new + s[b + len(b_mark):]

U = 'https://save-the-date-guadalupe-y-luis.vercel.app'

# ── HEAD ──
rep('<title>Save the Date · Nubia Brisia &amp; Luis Ricardo · 05 · VI · 2027</title>',
    '<title>Save the Date · Guadalupe &amp; Luis Alberto · 07 · VIII · 2027</title>')
rep('content="Invitación de boda de Nubia Brisia y Luis Ricardo — 5 de junio de 2027 · Ciudad de México"',
    'content="Save the Date de Guadalupe y Luis Alberto — 7 de agosto de 2027 · Ciudad de México"')
rep('content="Save the Date · Nubia Brisia & Luis Ricardo · 5 jun 2027"',
    'content="Save the Date · Guadalupe & Luis Alberto · 7 ago 2027"')
rep('content="Guarda la fecha — Ciudad de México · 5 de junio de 2027 · Invitación formal próximamente"',
    'content="Guarda la fecha — Ciudad de México · 7 de agosto de 2027 · Invitación formal próximamente"')
rep('https://save-the-date-nubia-y-luis.vercel.app/og-image.jpg', U + '/og-image.jpg')

# ── LOADER ──
rep('<span class="ld-mono foil-text">B<i>&amp;</i>R</span>', '<span class="ld-mono foil-text">L<i>&amp;</i>G</span>')
rep('<p class="ld-date">05 · 06 · 2027</p>', '<p class="ld-date">07 · 08 · 2027</p>')

# ── INTRO de Nubia (video con Jesús + música del reel): fuera ──
cut('<audio id="introAudio"', '</audio>')
cut('<div id="intro-screen"', '</div>')
rep('  window.__introOn = true;', '  window.__introOn = false;')
rep('    prepareInvitation();\n    playIntro();', '    prepareInvitation();')
rep("    var scr = document.getElementById('intro-screen'); if (scr) scr.classList.add('on');\n", '')

# ── MÚSICA ──
rep('https://bsjoelxktbvlavfoozhk.supabase.co/storage/v1/object/public/fotos-clientes/audio/boda-nubia-brisia-luis-ricardo/cancion.mp3',
    'https://bsjoelxktbvlavfoozhk.supabase.co/storage/v1/object/public/fotos-clientes/audio/boda-guadalupe-luis/cancion.mp3')

# ── HERO ──
rep('aria-label="Nubia Brisia y Luis Ricardo"', 'aria-label="Guadalupe y Luis Alberto"')
rep("url('fotos/foto2.jpg')", "url('fotos/hero.jpg')")
rep('id="hN1">Nubia Brisia</span>', 'id="hN1">Guadalupe</span>')
rep('id="hN2">Luis Ricardo</span>', 'id="hN2">Luis Alberto</span>')
rep('<p class="h-date">05 · Junio · 2027</p>', '<p class="h-date">07 · Agosto · 2027</p>')

# ── INVITE ──
rep('<h2 class="heading rvc foil-text">Nubia Brisia &amp; Luis Ricardo</h2>', '<h2 class="heading rvc foil-text">Guadalupe &amp; Luis Alberto</h2>')
rep('    Sábado, 5 de junio de 2027<br>', '    Sábado, 7 de agosto de 2027<br>')
s, n = re.subn(r'<p class="qt-txt">.*?</p>',
    '<p class="qt-txt">«El amor todo lo sufre, todo lo cree, todo lo espera, todo lo soporta. El amor nunca deja de ser.»</p>', s, count=1, flags=re.S)
assert n == 1
rep('<span class="qt-sig">Thomas S. Monson / Ronald A. Rasband</span>', '<span class="qt-sig">1 Corintios 13:7-8</span>')

# ── COUNTDOWN estilo plantilla 98 (anillos radiales en tarjeta de cristal) ──
def unit(k, lbl, col):
    return ('''      <div class="cd2-unit" id="cd-item-%s">
        <div class="cd2-ring-wrap">
          <svg viewBox="0 0 120 120" aria-hidden="true">
            <circle class="cd2-ring-bg" cx="60" cy="60" r="52"/>
            <circle class="cd2-ring-glow" cx="60" cy="60" r="52" stroke="%s" transform="rotate(-90 60 60)"/>
            <circle class="cd2-ring-progress" cx="60" cy="60" r="52" stroke="%s" transform="rotate(-90 60 60)" id="ring-%s"/>
          </svg>
          <div class="cd2-value"><span class="cd2-num" id="cd-%s">--</span><span class="cd2-lbl">%s</span></div>
        </div>
      </div>
''' % (k, col, col, k, k, lbl))
NEW = ('''<div class="cd2-container">
    <div class="cd2-grid">
''' + unit('d', 'Días', '#DDE2EA') + unit('h', 'Horas', '#5B8FEA') + unit('m', 'Minutos', '#5B8FEA') + unit('s', 'Segundos', '#DDE2EA') +
'''    </div>
    <div class="cd2-quote"><p>Cada segundo más cerca de nuestro gran día</p></div>
  </div>
''')
a = s.find('<div class="cd-ring-grid">'); b = s.find('<div class="cd-wave-bot"', a); assert a > 0 and b > a
s = s[:a] + NEW + '\n  ' + s[b:]
rep('''  el.style.strokeDashoffset = (RING_C * (1 - c)).toFixed(2);''',
    '''  el.style.strokeDashoffset = (RING_C * (1 - c)).toFixed(2);
  const g = el.previousElementSibling;
  if (g) g.style.strokeDashoffset = el.style.strokeDashoffset;''')
rep("gsap.fromTo('.cd-ring-item', {opacity:0, y:22}", "gsap.fromTo('.cd2-unit', {opacity:0, scale:.6}")
s = s.replace("{opacity:1, y:0, duration:.65, stagger:.11, ease:'power3.out', immediateRender:false, scrollTrigger:{ trigger:'#countdown'",
              "{opacity:1, scale:1, duration:1, stagger:.15, ease:'back.out(2)', immediateRender:false, scrollTrigger:{ trigger:'#countdown'", 1)
rep('const WED = new Date(\'2027-06-05T11:00:00-06:00\');', 'const WED = new Date(\'2027-08-07T20:00:00-06:00\');')

# ── CALENDARIO ──
s, n = re.subn(r'https://calendar\.google\.com/calendar/render\?action=TEMPLATE[^"]*',
    'https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Boda+de+Guadalupe+%26+Luis+Alberto&amp;dates=20270807/20270808&amp;ctz=America/Mexico_City&amp;details=Save+the+Date+%C2%B7+Invitaci%C3%B3n+formal+pr%C3%B3ximamente&amp;location=Ciudad+de+M%C3%A9xico', s)
assert n == 1, n

# ── PRÓXIMAMENTE ──
rep('<p class="pronto-txt">Ceremonia religiosa en el Templo de la Ciudad de México y recepción en Ciudad de México.</p>',
    '<p class="pronto-txt">Ceremonia religiosa y recepción en la Ciudad de México.</p>')

# ── restos del JS de hospedaje (la sección ya no existe) ──
cut('<!-- 9b. HOSPEDAJE -->', '</script>', '')

# ── FOOTER ──
rep('<div class="ft-nms foil-text">Nubia Brisia &amp; Luis Ricardo</div>', '<div class="ft-nms foil-text">Guadalupe &amp; Luis Alberto</div>')
rep('<p class="ft-dt">05 · Junio · 2027</p>', '<p class="ft-dt">07 · Agosto · 2027</p>')

# ── PALETA: oro → plata metálica, azul noche → azul marino del cliente ──
rep('--lamina: linear-gradient(135deg,#6E5320 0%,#A87F2C 9%,#E6C87A 19%,#FBF0CE 27%,#DDB85E 36%,#9A742A 46%,#6E5320 54%,#B08A32 63%,#F3E3B4 72%,#D4AC55 81%,#8E6B26 91%,#6E5320 100%);',
    '--lamina: linear-gradient(135deg,#6B7380 0%,#9098A4 9%,#CDD3DB 19%,#F7F9FC 27%,#BCC3CC 36%,#8A929E 46%,#6B7380 54%,#A2AAB5 63%,#EEF1F5 72%,#C3C9D1 81%,#848C98 91%,#6B7380 100%);')
rep('--lamina-ink: #2E2007;', '--lamina-ink: #141C2A;')
HEX = {
 '#D4AF37':'#C0C0C0', '#F1DC8A':'#E6EAF0', '#9C7A1E':'#7D8591', '#FFF4CC':'#FFFFFF', '#F7E7CE':'#EEF2F8',
 '#E3C87F':'#D3D9E2', '#B8932A':'#8E96A2', '#6E5320':'#5F6774', '#6B5B45':'#5C6470', '#FFF6DA':'#F6F8FB',
 '#FFFBF2':'#FBFCFE', '#E8D2AA':'#D7DCE4', '#F3E3C2':'#E4E8EE', '#FBEBC0':'#EDF0F5', '#E6C766':'#C9CED6',
 '#FBF7EF':'#F7F9FC', '#FBF6EC':'#F6F8FB', '#FBF3E2':'#F3F5F9', '#FBF1DE':'#F1F4F8', '#EFE6D5':'#E7EBF1',
 '#EFE7DA':'#E7EBF1', '#B9A88C':'#A3AAB5', '#FFFBEA':'#FFFFFF',
 '#A87F2C':'#9098A4', '#E6C87A':'#CDD3DB', '#FBF0CE':'#F7F9FC', '#DDB85E':'#BCC3CC', '#9A742A':'#8A929E',
 '#B08A32':'#A2AAB5', '#F3E3B4':'#EEF1F5', '#D4AC55':'#C3C9D1', '#8E6B26':'#848C98',
 # azul noche → azul marino con matiz del #0042A9
 '#0A1430':'#061A45', '#0E1A3C':'#0A2152', '#0D1838':'#08204F', '#13224A':'#0E2A63', '#0F1C40':'#0B2457',
 '#0B1634':'#071C4A', '#0F1B3E':'#0B2355', '#0C1736':'#081E4C', '#1E3A8A':'#0042A9', '#4A7BB7':'#4F86E6',
 '#2B4C9A':'#1D55C0',
}
for k, v in HEX.items():
    s = re.sub(re.escape(k), v, s, flags=re.I)
RGBA = {'212,175,55':'192,198,208', '212,166,68':'190,196,206', '228,196,120':'214,220,230', '226,184,96':'206,212,222',
        '226,180,86':'204,210,220', '214,172,85':'196,202,212', '210,185,120':'200,206,216', '180,150,80':'170,178,192'}
for k, v in RGBA.items():
    s = re.sub(r'rgba\(\s*' + k.replace(',', r'\s*,\s*') + r'\s*,', 'rgba(' + v + ',', s)

# ── CSS nuevo ──
rep('  </style>', '''/* COUNTDOWN estilo plantilla 98 · cristal azul marino + anillos plata/azul */
.cd2-container{position:relative;overflow:hidden;max-width:360px;margin:6px auto 0;padding:40px 20px 34px;border-radius:28px;
  background:linear-gradient(145deg,rgba(255,255,255,.08),rgba(79,134,230,.06));border:1px solid rgba(192,198,208,.24);
  backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);box-shadow:0 14px 48px rgba(0,8,30,.45),inset 0 1px 0 rgba(255,255,255,.14)}
.cd2-container::before{content:'';position:absolute;top:-1px;left:15%;right:15%;height:1.5px;background:linear-gradient(90deg,transparent,#C0C0C0 25%,#5B8FEA 50%,#E6EAF0 75%,transparent)}
.cd2-container::after{content:'';position:absolute;bottom:-1px;left:25%;right:25%;height:1px;background:linear-gradient(90deg,transparent,rgba(192,198,208,.35),transparent)}
.cd2-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:28px 18px;max-width:300px;margin:0 auto}
.cd2-unit{display:flex;justify-content:center}
.cd2-ring-wrap{position:relative;width:120px;height:120px}
.cd2-ring-wrap svg{width:100%;height:100%;overflow:visible}
.cd2-ring-bg{fill:none;stroke:rgba(192,198,208,.16);stroke-width:2.5}
.cd2-ring-progress,.cd2-ring-glow{fill:none;stroke-linecap:round;stroke-dasharray:326.73;stroke-dashoffset:326.73;transition:stroke-dashoffset 1.2s cubic-bezier(.22,1,.36,1)}
.cd2-ring-progress{stroke-width:3}
.cd2-ring-glow{stroke-width:9;filter:blur(6px);opacity:.35}
.cd2-value{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.cd2-num{font-family:'Playfair Display',serif;font-weight:600;font-size:36px;line-height:1;color:#F4F6FA;font-variant-numeric:tabular-nums}
.cd2-lbl{font-family:'Jost',sans-serif;font-weight:500;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#C9D3E3;margin-top:6px}
.cd2-quote{text-align:center;margin-top:26px;padding-top:18px;border-top:1px solid rgba(192,198,208,.16)}
.cd2-quote p{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:17px;line-height:1.6;color:rgba(238,242,248,.9)}
#cd-item-s.tick .cd2-ring-wrap{animation:cd2Pulse .6s ease-out}
@keyframes cd2Pulse{0%{transform:scale(1)}40%{transform:scale(1.035)}100%{transform:scale(1)}}
@media(prefers-reduced-motion:reduce){.cd2-ring-progress,.cd2-ring-glow{transition:none}#cd-item-s.tick .cd2-ring-wrap{animation:none}}
/* constelaciones plateadas del loader */
.ld-const path{stroke:rgba(214,220,230,.55)!important}
  </style>''')

io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
left = [w for w in ['Nubia', 'Brisia', 'Ricardo', 'B<i>', '2027-06', 'Jesús', 'Monson', 'D\'Alan', 'Iztapalapa'] if w in s]
print('ok', len(s), 'restos:', left)
