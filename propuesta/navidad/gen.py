# Anuncios Navidad 2+1 (hasta 25-dic-2026). Correr: python3 gen.py
import random
random.seed(7)
def bokeh(n=38):
    s=[]
    for _ in range(n):
        x=random.randint(0,1080);y=random.randint(0,1350);r=random.randint(6,34)
        c=random.choice(['255,215,120','255,190,90','255,240,200','230,80,70'])
        a=random.uniform(.25,.7)
        s.append(f'<i style="left:{x}px;top:{y}px;width:{r*2}px;height:{r*2}px;background:radial-gradient(circle,rgba({c},{a:.2f}) 0%,rgba({c},0) 70%)"></i>')
    return '<div class="bok">'+''.join(s)+'</div>'
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:"DejaVu Sans",Arial,sans-serif;overflow:hidden;background:#0b2214;color:#fff;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0}
.bok{position:absolute;inset:0;pointer-events:none}.bok i{position:absolute;border-radius:50%;display:block}
.logo{position:absolute;top:34px;left:40px;background:#fff;border-radius:14px;padding:8px 12px;z-index:3}.logo img{height:70px;display:block}
.tag{position:absolute;top:44px;right:40px;background:#b71c1c;border:3px solid #e6c66e;border-radius:30px;padding:10px 22px;font-weight:bold;font-size:22px;letter-spacing:1px;z-index:3}
.box{position:absolute;left:44px;right:44px;z-index:3}
h1{font-size:62px;line-height:1.08;font-weight:900;text-shadow:0 3px 14px rgba(0,0,0,.7)}
h1 span{color:#ffd76a}
.kick{font-size:26px;color:#ffd76a;font-weight:bold;letter-spacing:2px;text-transform:uppercase;text-shadow:0 2px 8px rgba(0,0,0,.7)}
.sub{font-size:28px;line-height:1.35;margin-top:14px;text-shadow:0 2px 10px rgba(0,0,0,.7)}
.price{display:inline-block;margin-top:20px;background:#fff;color:#1f5f2a;border-radius:18px;padding:12px 26px;border:4px solid #e6c66e}
.price small{display:block;font-size:20px;color:#555;font-weight:bold}
.price b{font-size:58px;font-weight:900}.price b i{font-size:24px;font-style:normal}
.price s{color:#b71c1c;font-size:26px;font-weight:bold}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.chips div{background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.55);border-radius:30px;padding:8px 16px;font-size:21px;font-weight:bold}
.chips div.r{background:#b71c1c;border-color:#e6c66e}
.cta{position:absolute;left:40px;right:40px;bottom:80px;background:#25a244;border-radius:40px;text-align:center;font-size:32px;font-weight:bold;padding:20px;box-shadow:0 6px 20px rgba(0,0,0,.4);z-index:3}
.fine{position:absolute;left:40px;right:40px;bottom:10px;font-size:13px;color:rgba(255,255,255,.8);text-align:center;z-index:3;line-height:1.3}
.rib{position:absolute;left:0;right:0;height:16px;background:repeating-linear-gradient(90deg,#b71c1c 0 40px,#e6c66e 40px 46px);z-index:2}
.cards{display:flex;gap:16px}
.card{flex:1;background:rgba(255,255,255,.97);color:#1d3b24;border-radius:20px;border:4px solid #e6c66e;padding:18px 18px 16px;position:relative}
.card h3{font-size:30px;font-weight:900;color:#1f5f2a}.card .l{font-size:19px;color:#666;margin-top:4px}
.card .l s{color:#b71c1c;font-weight:bold}
.card .m{font-size:46px;font-weight:900;margin-top:6px}.card .m i{font-size:20px;font-style:normal}
.card .c{font-size:20px;margin-top:4px}.card .x{font-size:17px;color:#555;margin-top:8px;line-height:1.3}
.card.g{background:linear-gradient(160deg,#fff8e1,#ffe9a8)}
.badge{position:absolute;top:-18px;right:14px;background:#b71c1c;color:#fff;border:2px solid #e6c66e;border-radius:20px;font-size:16px;font-weight:bold;padding:4px 12px}
.strip{display:flex;gap:10px}.strip div{flex:1;height:200px;border-radius:14px;background-size:cover;background-position:center;border:3px solid #e6c66e;position:relative}
.strip span{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.65);font-size:16px;font-weight:bold;text-align:center;padding:5px}
'''
FINE='Vigencia al 25-dic-2026. Aplica en Previsión Gayosso Universal Pro y Premier Pro (no en Esencial Pro). {x} Certificado vacacional sujeto a condiciones; cuota de reservación desde $3,999. Imágenes de Capillas Marianas Nogalar, San Nicolás de los Garza.'
def page(body,fine):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}<div class="cta">💬 Escríbame por WhatsApp</div><div class="fine">{FINE.format(x=fine)}</div></body></html>'

# A · Nogalar de noche + regalo (precio "desde" mensual, patrón del ganador)
A=f'''<div class="bg" style="background-image:url(../fotos_nogalar/fachada_noche_sin_texto.jpg);background-position:38% center"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(0,0,0,.25) 0%,rgba(8,30,15,.25) 30%,rgba(8,30,15,.93) 56%)"></div>{bokeh()}
<div class="logo"><img src="../logo.jpg"></div><div class="tag">🎄 REGALO DE NAVIDAD</div>
<div class="box" style="top:610px"><div class="kick">✨ Esta Navidad, regale tranquilidad</div>
<h1>Contrate 2 servicios<br>y el <span>3º es de regalo</span> 🎁</h1>
<div class="sub">+ Certificado Vacacional · precios 2026 en la nueva <b>Capillas Marianas Nogalar</b></div>
<div class="price"><small>3 servicios Universal Pro desde</small><b>$2,514<i> al mes</i></b></div>
<div class="chips"><div>Precio congelado</div><div>Inhumación o cremación</div><div class="r">⏰ Hasta el 25 de diciembre</div></div></div>'''
# B · Elija su regalo: Universal vs Premier (contado por persona, cifras confirmadas)
B=f'''<div class="bg" style="background-image:url(../fotos_nogalar/sala_catafalco_candeleros.jpg);background-position:center 40%"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(8,30,15,.55) 0%,rgba(8,30,15,.75) 40%,rgba(8,30,15,.96) 60%)"></div>{bokeh(30)}
<div class="rib" style="top:0"></div>
<div class="logo" style="top:40px"><img src="../logo.jpg"></div><div class="tag" style="top:50px">🎄 PRECIOS 2026</div>
<div class="box" style="top:200px"><div class="kick">¡Un regalo extra para su familia!</div>
<h1>2 servicios + <span>el 3º sin costo</span> + Certificado Vacacional</h1>
<div class="sub">Proteja a 3 personas de su familia en la nueva casa funeraria de San Nicolás.</div></div>
<div class="box" style="top:500px"><div class="cards">
<div class="card"><h3>Universal Pro</h3><div class="l">2 a lista <s>$124,600</s></div><div class="m">$99,685</div><div class="c">por los <b>3 servicios</b> de contado</div><div class="x">= $33,228 por persona<br>o 3 pagos de $33,225</div></div>
<div class="card g"><div class="badge">★ MULTIPLAZA</div><h3>Premier Pro</h3><div class="l">2 a lista <s>$164,600</s></div><div class="m">$131,687</div><div class="c">por los <b>3 servicios</b> de contado</div><div class="x">= $43,896 por persona<br>Sala Premier 60 personas</div></div>
</div><div class="chips" style="margin-top:22px;justify-content:center"><div>🎁 3er servicio 100% transferible</div><div class="r">⏰ Hasta el 25 de diciembre</div></div>
<div class="strip" style="margin-top:26px"><div style="background-image:url(../fotos_nogalar/fachada_noche_sin_texto_vertical.jpg)"><span>Nueva Nogalar</span></div><div style="background-image:url(../fotos_nogalar/letrero_capillas_marianas_sn.jpg);background-position:28% 10%"><span>San Nicolás de los Garza</span></div><div style="background-image:url(../fotos_nogalar/nichos_madera_cristal.jpg)"><span>Mausoleo Nogalar</span></div></div></div>'''
# C · 3 por menos que 2 (tachado fuerte) + tira de fotos reales
C=f'''<div class="bg" style="background:radial-gradient(ellipse at 50% 20%,#1f5a33 0%,#0b2214 70%)"></div>{bokeh(46)}
<div class="logo"><img src="../logo.jpg"></div><div class="tag">🎄 NAVIDAD GAYOSSO</div>
<div class="box" style="top:170px;text-align:center"><div class="kick">Regale previsión a su familia</div>
<h1 style="font-size:78px;margin-top:8px">🎁 3 servicios<br><span>por menos de 2</span></h1>
<div class="price" style="margin-top:26px"><small>Universal Pro · 2 servicios a lista <s>$124,600</s></small><b>$99,685<i> por los 3</i></b></div>
<div class="sub" style="margin-top:16px">+ Certificado Vacacional · también en Premier Pro</div></div>
<div class="box" style="top:680px"><div class="strip" style="height:230px"><div style="background-image:url(../fotos_nogalar/fachada_noche_sin_texto_vertical.jpg)"><span>Nueva Nogalar</span></div><div style="background-image:url(../fotos_nogalar/sala_catafalco_frente.jpg)"><span>Salas de velación</span></div><div style="background-image:url(../fotos_nogalar/olivo_sala.jpg)"><span>Espacios para su familia</span></div></div>
<div class="chips" style="justify-content:center;margin-top:20px"><div>Precio congelado</div><div>Inhumación o cremación</div><div class="r">⏰ Hasta el 25 de diciembre</div></div>
<div class="sub" style="text-align:center;font-size:26px;margin-top:22px">🎄 Aparte hoy su folio: solo correo e INE, <b>sin pago ni compromiso</b></div></div>'''
fA='Desde $2,514.06 al mes = 3 servicios Universal Pro (2 + 1), 48 meses con tarjeta de crédito; precio de lista $186,900.'
fB='Precios de contado por 3 servicios (2 + 1). Listas: Universal $186,900 · Premier $246,900.'
fC='Contado por 3 servicios Universal Pro (2 + 1); lista $186,900.'
for n,b,f in [('navidad_A_nogalar_regalo',A,fA),('navidad_B_elija',B,fB),('navidad_C_3por2',C,fC)]:
    open(n+'.html','w').write(page(b,f))
