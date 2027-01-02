# Anuncios FRÍA Nogalar enero 2027 (captura 2 Esencial 827291 + nicho chico sup 827302, Fecha Precio 01/01/2027). Correr: python3 gen.py
import os, re
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, '..', 'navidad', 'gen.py')).read()
CSS = re.search(r"CSS='''(.*?)'''", src, re.S).group(1)
CSS += '''
.logo img{height:78px}
.tag{background:#1f5f2a}
.gold{background:linear-gradient(160deg,#fff8e1,#ffe9a8);color:#1d3b24;border-radius:20px;border:4px solid #e6c66e;padding:16px 22px;margin-top:18px}
.gold .t{font-size:22px;font-weight:bold;color:#1f5f2a}
.gold .m{font-size:64px;font-weight:900;color:#1f5f2a;line-height:1.05}.gold .m i{font-size:24px;font-style:normal}
.gold .l{font-size:19px;color:#555;margin-top:2px}
.gift{margin-top:14px;font-size:20px;line-height:1.35;border:2px dashed #e6c66e;border-radius:14px;padding:10px 14px;background:rgba(0,0,0,.35)}
'''
FINE = ('Capillas Marianas Nogalar, Av. Nogalar Sur 420 A, San Nicolás de los Garza, N.L. 2 servicios Previsión Gayosso Esencial Pro + nicho chico 2 urnas '
        '(Mausoleo Nogalar). Precio de lista $134,649.99; desde 48 × $1,901.69 con tarjeta de crédito (total $91,427.34, ahorro 32.1%). '
        'Vigente al 31-ene-2027. Certificado vacacional con tarjeta de crédito: tarifa regular $24,995, reservación desde $3,999. Folios limitados · aplican restricciones.')
GIFT = '🎁 + Certificado vacacional de obsequio con tarjeta de crédito · Folios limitados · aplican restricciones'

def page(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}'
            f'<div class="cta">💬 Le agendo su visita por WhatsApp</div><div class="fine">{FINE}</div></body></html>')

PRICE = '''<div class="gold"><div class="t">2 servicios + nicho para 2 urnas de regalo</div>
<div class="m">desde $1,902<i> al mes</i></div><div class="l">48 meses con tarjeta de crédito · sin enganche · precio congelado</div></div>'''

# A · Remake del ganador "Nueva Nogalar preventa" ($9–13): letrero real + nicho de regalo + visita
A = f'''<div class="bg" style="background-image:url(../fotos_nogalar/letrero_capillas_marianas_sn.jpg);background-position:28% 12%"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(0,0,0,.10) 0%,rgba(8,30,15,.30) 26%,rgba(8,30,15,.95) 48%)"></div>
<div class="logo"><img src="../logo_150_gayosso.jpg"></div><div class="tag">PREVENTA NOGALAR · ENERO</div>
<div class="box" style="top:590px"><div class="kick">Nueva casa funeraria Gayosso en San Nicolás</div>
<h1>Preventa Nogalar:<br><span>el nicho va de regalo</span></h1>
<div class="sub">Contrate 2 servicios y llévese un nicho para 2 urnas. Le agendo su visita para conocerla.</div>
{PRICE}<div class="gift">{GIFT}</div></div>'''

# B · Cuesta de enero: "Empiece 2027 con su familia protegida"
B = f'''<div class="bg" style="background-image:url(../fotos_nogalar/fachada_noche_sin_texto.jpg);background-position:40% center"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(8,30,15,.20) 0%,rgba(8,30,15,.35) 28%,rgba(8,30,15,.95) 50%)"></div>
<div class="logo"><img src="../logo_150_gayosso.jpg"></div><div class="tag">CONDICIONES DE ENERO</div>
<div class="box" style="top:590px"><div class="kick">Capillas Marianas Nogalar · San Nicolás</div>
<h1>Empiece 2027 con<br><span>su familia protegida</span></h1>
<div class="sub">Una mensualidad fija que no sube, y su familia no decide ni paga en el momento más difícil.</div>
{PRICE}<div class="gift">{GIFT}</div></div>'''

for n, b in [('nogalar_ene_A_nicho_regalo', A), ('nogalar_ene_B_empiece_2027', B)]:
    open(os.path.join(D, n + '.html'), 'w').write(page(b))
