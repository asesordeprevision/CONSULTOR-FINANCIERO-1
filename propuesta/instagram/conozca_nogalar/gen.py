# Carrusel "Conozca Capillas Marianas Nogalar" (1080x1350), fotos reales, SIN precios (no caduca)
# Uso: python3 gen.py && for f in c*.html; do node ../../render.js $PWD/$f $PWD/${f%.html}.png 1080 1350; done
import sys
sys.path.insert(0, '../carrusel_dic')
F = '../../fotos_nogalar/'
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:'DejaVu Sans',Arial,sans-serif;color:#fff;background:#0f2a1c;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:var(--p,center)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 48%,rgba(8,30,18,.92) 80%)}
.top{position:absolute;top:34px;left:40px;display:flex;align-items:center;gap:16px;font-size:22px;letter-spacing:2px;font-weight:700;text-shadow:0 2px 8px rgba(0,0,0,.6)}
.top img{height:58px}
.n{position:absolute;top:40px;right:40px;font-size:20px;background:rgba(0,0,0,.4);padding:6px 16px;border-radius:20px}
.c{position:absolute;left:60px;right:60px;bottom:150px;text-align:left}
.tag{display:inline-block;background:#b8262b;border:3px solid #f3d27a;border-radius:40px;padding:8px 26px;font-size:22px;font-weight:700;letter-spacing:3px;margin-bottom:22px}
h1{font-size:58px;line-height:1.12;font-weight:700;text-shadow:0 3px 14px rgba(0,0,0,.6)}
h1 b{color:#f3d27a}
p{font-size:29px;line-height:1.4;margin-top:16px;opacity:.95}
.steps{margin-top:22px}
.step{display:flex;gap:18px;align-items:center;background:rgba(255,255,255,.95);color:#1d3b2a;border-radius:18px;padding:14px 20px;margin-bottom:12px;font-size:26px;line-height:1.3}
.step i{font-style:normal;flex:none;width:54px;height:54px;border-radius:50%;background:#17633a;color:#fff;font-size:28px;font-weight:800;display:flex;align-items:center;justify-content:center}
.band{position:absolute;left:0;right:0;bottom:0;height:110px;background:#7b8a3c;display:flex;align-items:center;justify-content:space-between;padding:0 40px}
.band .a{font-size:24px;font-weight:700;line-height:1.15}.band .a span{display:block;font-size:19px;font-weight:400}
.band .w{font-size:30px;font-weight:800}.band .w span{display:block;font-size:17px;font-weight:600;letter-spacing:2px}
.band .r{display:flex;align-items:center;gap:12px;font-size:20px}.band .r img{height:62px}"""
BAND = """<div class="band"><div class="a">ABRAHAM CUTIPA<span>Asesor certificado · Previsión Gayosso</span></div>
<div class="w"><span>WHATSAPP</span>81 1627 6206</div>
<div class="r"><img src="logo_g_blanco.png">Preventa<br>Nogalar</div></div>"""
S = [
 ('fachada_real_vertical.jpg', 'center 30%', """<span class="tag">PREVENTA</span>
<h1>Conozca la nueva <b>Capillas Marianas Nogalar</b></h1>
<p>Grupo Gayosso en Av. Nogalar Sur, San Nicolás de los Garza. Deslice para recorrerla →</p>"""),
 ('lobby_recepcion_amplio.jpg', 'center', """<h1>Espacios <b>amplios y luminosos</b></h1>
<p>Recepción con atención personalizada para que su familia no tenga que preocuparse por nada.</p>"""),
 ('sala_catafalco_helechos_vertical.jpg', 'center 45%', """<h1>Salas de velación <b>cálidas y serenas</b></h1>
<p>Madera, mármol y vegetación natural: un lugar digno para despedir y acompañar.</p>"""),
 ('capilla_ecumenica_altar.jpg', '40% center', """<h1>Capilla <b>ecuménica</b></h1>
<p>Un espacio de recogimiento abierto a todas las familias, sea cual sea su creencia.</p>"""),
 ('nichos_madera_cristal.jpg', 'center', """<h1>Mausoleo con <b>nichos a perpetuidad</b></h1>
<p>Un lugar propio y permanente para reunirse y recordar, para 2, 4 u 8 urnas.</p>"""),
 ('abraham_capilla_ecumenica.jpg', '70% center', """<h1>Le acompaño <b>personalmente</b> en su recorrido</h1>
<div class="steps">
<div class="step"><i>1</i><div><b>Folio</b> con su correo e INE, sin pago ni compromiso.</div></div>
<div class="step"><i>2</i><div><b>Cita</b> por WhatsApp para visitar Nogalar.</div></div>
<div class="step"><i>3</i><div><b>Recorrido</b> y resuelvo todas sus dudas.</div></div>
</div>"""),
]
for i, (foto, pos, body) in enumerate(S, 1):
    open(f'c{i}.html', 'w').write(f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url('{F}{foto}');--p:{pos}"></div><div class="sh"></div>
<div class="top"><img src="logo_pf_blanco.png"></div><div class="n">{i}/{len(S)}</div>
<div class="c">{body}</div>{BAND}</body></html>""")
print(len(S))
