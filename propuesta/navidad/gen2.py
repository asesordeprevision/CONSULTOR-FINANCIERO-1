# Navidad v2 "Elija su regalo" (preventa Nogalar, hasta 25-dic-2026). Correr: python3 gen2.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import CSS, bokeh

CSS2 = CSS + '''
.two{display:flex;gap:16px}
.gift{flex:1;background:rgba(255,255,255,.97);color:#1d3b24;border-radius:22px;border:4px solid #e6c66e;overflow:hidden;position:relative}
.gift .ph{height:320px;background-size:cover;background-position:center}
.gift .in{padding:14px 16px 16px}
.gift .k{font-size:17px;font-weight:bold;color:#b71c1c;letter-spacing:1px}
.gift h3{font-size:31px;font-weight:900;color:#1f5f2a;line-height:1.1;margin-top:4px}
.gift .q{font-size:19px;color:#444;margin-top:6px;line-height:1.3}
.gift .m{font-size:20px;margin-top:10px;color:#333}.gift .m b{font-size:44px;font-weight:900;color:#1f5f2a}
.gift .m i{font-size:18px;font-style:normal}
.gift.g{background:linear-gradient(160deg,#fff8e1,#ffe9a8)}
.or{position:absolute;left:50%;transform:translate(-50%,0);top:140px;z-index:4;background:#b71c1c;border:3px solid #e6c66e;border-radius:50%;width:66px;height:66px;line-height:60px;text-align:center;font-size:22px;font-weight:900}
.big{font-size:150px;line-height:1}
'''
FINE = ('Preventa Capillas Marianas Nogalar (San Nicolás de los Garza), vigente al 25-dic-2026. '
        'Nicho de regalo: 2 servicios Previsión Gayosso Esencial Pro + nicho chico 2 urnas, Mausoleo Nogalar, '
        'desde $1,816.24 al mes a 48 meses con tarjeta de crédito. 3er servicio de regalo: 3 servicios Universal Pro (2 + 1) '
        'desde $2,514.06 al mes a 48 meses con tarjeta de crédito; también en Premier Pro. '
        'Certificado vacacional sujeto a condiciones, cuota de reservación desde $3,999.')

def page(body, cta='💬 Elija su regalo por WhatsApp'):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{body}'
            f'<div class="cta">{cta}</div><div class="fine">{FINE}</div></body></html>')

def gifts(top):
    return f'''<div class="box" style="top:{top}px"><div class="two" style="position:relative">
<div class="gift g"><div class="ph" style="background-image:url(../fotos_nogalar/nichos_madera_cristal.jpg)"></div>
<div class="in"><div class="k">🎁 REGALO 1</div><h3>Un nicho para 2 urnas</h3>
<div class="q">Contrate 2 servicios y el nicho es de regalo</div>
<div class="m">desde <b>$1,816</b><i> al mes</i></div></div></div>
<div class="or">o</div>
<div class="gift"><div class="ph" style="background-image:url(../fotos_nogalar/sala_catafalco_frente.jpg)"></div>
<div class="in"><div class="k">🎁 REGALO 2</div><h3>Un 3er servicio funerario</h3>
<div class="q">Contrate 2 servicios y el 3º es de regalo</div>
<div class="m">desde <b>$2,514</b><i> al mes</i></div></div></div>
</div></div>'''

# D · Elija su regalo (dos tarjetas, mismo patrón que el ganador: regalo tangible + "desde" + foto real)
D = f'''<div class="bg" style="background:radial-gradient(ellipse at 50% 10%,#1f5a33 0%,#0b2214 72%)"></div>{bokeh(40)}
<div class="rib" style="top:0"></div>
<div class="logo" style="top:40px"><img src="../logo.jpg"></div><div class="tag" style="top:50px">🎄 PREVENTA NOGALAR</div>
<div class="box" style="top:175px;text-align:center"><div class="kick">Regalo de Navidad · hasta el 25 de diciembre</div>
<h1 style="font-size:70px;margin-top:6px">Contrate 2 servicios<br>y <span>elija su regalo</span> 🎁</h1></div>
{gifts(420)}
<div class="box" style="top:1000px;text-align:center"><div class="chips" style="justify-content:center"><div>+ Certificado Vacacional</div><div>Precio congelado</div><div>Inhumación o cremación</div></div>
<div class="sub" style="font-size:24px;margin-top:14px">Nueva <b>Capillas Marianas San Nicolás</b> · aparte con correo e INE, sin pago</div></div>'''

# E · Remake de "A días de abrir" (el mejor de diciembre, $9–10): novedad de Nogalar + regalo + visita
E = f'''<div class="bg" style="background-image:url(../fotos_nogalar/letrero_capillas_marianas_sn.jpg);background-position:28% 12%"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(0,0,0,.10) 0%,rgba(8,30,15,.30) 28%,rgba(8,30,15,.94) 52%)"></div>{bokeh(30)}
<div class="logo"><img src="../logo.jpg"></div><div class="tag">🎄 ABRIMOS EN DICIEMBRE</div>
<div class="box" style="top:560px"><div class="kick">Nueva casa funeraria Gayosso en San Nicolás</div>
<h1>Regalo de preventa:<br><span>un nicho o un 3er servicio</span></h1>
<div class="sub">Contrate 2 servicios y elija cuál se lleva de regalo esta Navidad. Le agendo su visita para conocerla.</div>
<div class="price"><small>2 servicios + nicho de regalo desde</small><b>$1,816<i> al mes</i></b></div>
<div class="chips"><div>🎁 o el 3er servicio desde $2,514</div><div>+ Certificado Vacacional</div><div class="r">⏰ Hasta el 25 de diciembre</div></div></div>'''

# F · Moño de regalo: emoción navideña + simplicidad (2 regalos en chips grandes)
F = f'''<div class="bg" style="background-image:url(../fotos_nogalar/fachada_noche_sin_texto.jpg);background-position:40% center"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(8,30,15,.35) 0%,rgba(8,30,15,.55) 35%,rgba(8,30,15,.95) 58%)"></div>{bokeh(46)}
<div class="logo"><img src="../logo.jpg"></div><div class="tag">🎄 NAVIDAD GAYOSSO</div>
<div class="box" style="top:300px;text-align:center"><div class="big">🎁</div>
<h1 style="font-size:66px;margin-top:10px">Esta Navidad,<br>el regalo <span>lo elige usted</span></h1></div>
<div class="box" style="top:800px">
<div class="card g" style="padding:18px 22px"><div style="font-size:24px;font-weight:bold;color:#b71c1c">AL CONTRATAR 2 SERVICIOS, SE LLEVA:</div>
<div style="font-size:34px;font-weight:900;margin-top:10px">🕊️ Un nicho para 2 urnas<span style="color:#b71c1c"> · o · </span>un 3er servicio</div>
<div style="font-size:22px;margin-top:10px;color:#333">+ Certificado Vacacional · precio congelado · inhumación o cremación</div>
<div class="m" style="margin-top:10px">desde $1,816<i> al mes</i></div></div>
<div class="chips" style="justify-content:center;margin-top:18px"><div>Preventa Capillas Marianas San Nicolás</div><div class="r">⏰ Hasta el 25 de diciembre</div></div></div>'''

for n, b in [('navidad_D_elija_regalo', D), ('navidad_E_abrimos_regalo', E), ('navidad_F_mono_regalo', F)]:
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.html'), 'w').write(page(b))
