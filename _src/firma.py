# STD alineado a la invitación: constelación de plata que se traza, Sparkles 21st plata, nombres en Playfair, destello en el loader
import io, re, sys
P = r'C:/Users/aleja/save-the-date-guadalupe-y-luis/index.html'
INV = r'C:/Users/aleja/boda-guadalupe-y-luis-alberto/'
s = io.open(P, encoding='utf-8').read()
rd = lambda p: io.open(p, encoding='utf-8').read()

def rep(o, n, c=1):
    global s
    k = s.count(o)
    if k != c: sys.exit('ERR %d %r' % (k, o[:90]))
    s = s.replace(o, n)

css = rd(INV + '_src/firma/firma.css')
css += '\n#hero .h-clip{overflow:visible}\n'
head_end = s.find('</head>'); st = s.rfind('</style>', 0, head_end)
s = s[:st] + '\n' + css + '\n' + s[st:]

SP = '<div class="sp21" aria-hidden="true"><canvas></canvas><div class="sp-curve"></div><div class="sp-line"></div><div class="sp-line2"></div></div>'
rep('  <div class="h-particles" id="hPart"></div>\n', '  <div class="h-particles" id="hPart"></div>\n  <canvas class="cst" data-modo="trazar" aria-hidden="true"></canvas>\n')
rep('    <div class="gline" style="margin-top:28px" id="hLine"></div>', '    <div id="hLine">' + SP.replace('class="sp21"', 'class="sp21" style="margin-top:14px"') + '</div>')
rep('<footer id="footer">\n', '<footer id="footer">\n  <canvas class="cst" data-modo="apagar" aria-hidden="true"></canvas>\n')
rep('  <div class="ft-nms foil-text">Guadalupe &amp; Luis Alberto</div>\n  <div class="gline" style="margin-top:22px"></div>',
    '  <div class="ft-nms foil-text">Guadalupe &amp;</div>\n  <div class="ft-nms foil-text">Luis Alberto</div>\n  ' + SP)

# loader: estrellas en los vértices
m = re.search(r'<svg class="ld-const"[^>]*>(.*?)</svg>', s, re.S); assert m
pts = []
for d in re.findall(r'd="([^"]+)"', m.group(1)):
    for xy in re.findall(r'([\d.]+) ([\d.]+)', d):
        if xy not in pts: pts.append(xy)
circles = ''.join('<circle class="ld-star" cx="%s" cy="%s" r="2.2" style="animation-delay:-%.1fs"/>' % (x, y, (i * .37) % 2.6) for i, (x, y) in enumerate(pts))
s = s[:m.end() - 6] + circles + s[m.end() - 6:]

e = s.rfind('</body>')
s = s[:e] + '<!-- FIRMA (igual que la invitación) -->\n' + rd(INV + '_src/firma/constelacion.js') + s[e:]
io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(s))
