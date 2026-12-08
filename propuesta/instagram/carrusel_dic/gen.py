# Carrusel Instagram @abrahamcutipaprevision · diciembre 2026 (1080x1350)
# Uso: python3 gen.py && for f in s*.html; do node ../../render.js $PWD/$f $PWD/${f%.html}.png 1080 1350; done
F = '../../fotos_nogalar/'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:'DejaVu Sans',Arial,sans-serif;color:#fff;background:#0f2a1c;position:relative}
.bg{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:blur(var(--b,7px)) brightness(.62)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.25) 45%,rgba(8,30,18,.85))}
.c{position:absolute;left:70px;right:70px;top:70px;bottom:150px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.logo{width:300px}
.g{width:96px}
h1{font-size:62px;line-height:1.14;font-weight:700;text-shadow:0 3px 14px rgba(0,0,0,.6);margin-top:34px}
h1 b{color:#f3d27a}
h2{font-size:30px;font-weight:400;margin-top:22px;line-height:1.35;text-shadow:0 2px 8px rgba(0,0,0,.6)}
.tag{display:inline-block;background:#b8262b;border:3px solid #f3d27a;border-radius:40px;padding:10px 30px;font-size:26px;font-weight:700;letter-spacing:3px}
.price{font-size:150px;font-weight:800;color:#f3d27a;line-height:1;margin-top:18px;text-shadow:0 4px 20px rgba(0,0,0,.6)}
.price small{font-size:46px;color:#fff}
.box{background:rgba(255,255,255,.95);color:#1d3b2a;border-radius:26px;padding:28px 34px;margin-top:30px;width:100%;border:4px solid #d9b45a}
.box p{font-size:30px;line-height:1.45}
.box .t{font-size:24px;color:#555;margin-top:6px}
.list{margin-top:34px;width:100%;text-align:left}
.list div{background:rgba(255,255,255,.12);border-left:8px solid #d9b45a;border-radius:14px;padding:20px 26px;margin-bottom:20px;font-size:35px;line-height:1.35;backdrop-filter:blur(4px)}
.list b{color:#f3d27a}
.cols{display:flex;gap:18px;margin-top:34px;width:100%}
.col{flex:1;background:rgba(255,255,255,.95);color:#1d3b2a;border-radius:22px;padding:28px 18px;text-align:left;font-size:26px;line-height:1.55}
.col h3{font-size:30px;text-align:center;color:#17633a;margin-bottom:10px}
.col.p{border:4px solid #d9b45a}
.fine{position:absolute;left:70px;right:70px;bottom:128px;font-size:17px;color:rgba(255,255,255,.85);text-align:center;line-height:1.4}
.band{position:absolute;left:0;right:0;bottom:0;height:110px;background:#7b8a3c;display:flex;align-items:center;justify-content:space-between;padding:0 40px}
.band .a{font-size:24px;font-weight:700;line-height:1.15}.band .a span{display:block;font-size:19px;font-weight:400}
.band .w{font-size:30px;font-weight:800}.band .w span{display:block;font-size:17px;font-weight:600;letter-spacing:2px}
.band .r{display:flex;align-items:center;gap:12px;font-size:20px}.band .r img{height:62px}
.n{position:absolute;top:30px;right:34px;font-size:20px;background:rgba(0,0,0,.35);padding:6px 16px;border-radius:20px}
.steps{width:100%;margin-top:30px;text-align:left}
.step{display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.95);color:#1d3b2a;border-radius:20px;padding:20px 24px;margin-bottom:16px;font-size:31px;line-height:1.35}
.step i{font-style:normal;flex:none;width:64px;height:64px;border-radius:50%;background:#17633a;color:#fff;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center}
.btn{margin-top:22px;background:#25d366;color:#fff;font-size:40px;font-weight:800;border-radius:60px;padding:22px 50px;box-shadow:0 6px 20px rgba(0,0,0,.35)}
.grid{display:flex;flex-direction:column;gap:16px;margin-top:30px;width:100%}
.row{display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.95);color:#1d3b2a;border-radius:20px;padding:20px 28px;text-align:left}
.row h3{font-size:32px;color:#17633a}.row h3 span{display:block;font-size:20px;color:#666;font-weight:400}
.row .v{text-align:right;font-size:22px;color:#444}.row .v b{display:block;font-size:38px;color:#1d3b2a}
"""
BAND = """<div class="band"><div class="a">ABRAHAM CUTIPA<span>Asesor certificado · Previsión Gayosso</span></div>
<div class="w"><span>WHATSAPP</span>81 1627 6206</div>
<div class="r"><img src="logo_g_blanco.png">Preventa<br>Nogalar</div></div>"""
FINE = "Previsión Gayosso · preventa Capillas Marianas Nogalar, San Nicolás. Precios de diciembre 2026 sujetos a disponibilidad; se confirman en su cotización. Meses sin intereses pagando a tiempo."

slides = []
def s(foto, body, blur=7, pos='center', fine=''):
    slides.append((foto, body, blur, pos, fine))

s('fachada_dia_letras.jpg', """<img class="logo" src="logo_pf_blanco.png">
<div style="margin-top:40px"><span class="tag">PREVENTA DE DICIEMBRE</span></div>
<h1>Deje resuelto el plan de su familia <b>antes de que termine el año</b></h1>
<h2>Nueva Capillas Marianas Nogalar<br>en San Nicolás de los Garza</h2>
<h2 style="margin-top:70px;font-weight:700">Deslice para ver las opciones →</h2>""", blur=4)

s('sala_amplia_sillones.jpg', """<img class="g" src="logo_g_blanco.png">
<h1>¿Sabía que su plan de <b>previsión Gayosso</b>…?</h1>
<div class="list">
<div><b>Es ambivalente:</b> al momento se elige inhumación o cremación.</div>
<div><b>Es 100% transferible:</b> usted decide qué familiar lo usa.</div>
<div><b>Tiene precio congelado:</b> lo que contrata hoy no sube.</div>
<div><b>No cobra intereses</b> pagando a tiempo, y puede adelantar pagos sin penalización.</div>
</div>""")

s('sala_catafalco_candeleros.jpg', """<img class="g" src="logo_g_blanco.png">
<h1>Elija la <b>categoría</b> para su familia</h1>
<div class="cols">
<div class="col"><h3>Esencial Pro</h3>▪ Sala para 20 personas<br>▪ Ataúd metálico<br>▪ Urna de madera<br>▪ Embalsamado y arreglo<br>▪ Cafetería básica</div>
<div class="col"><h3>Universal Pro</h3>▪ Sala para 40 personas<br>▪ Ataúd de metal o madera<br>▪ Urna de madera<br>▪ Embalsamado y arreglo<br>▪ Cafetería básica</div>
<div class="col p"><h3>Premier Pro</h3>▪ Sala Premier, 60 personas<br>▪ Ataúd y urna de lujo<br>▪ Copia de acta de defunción<br>▪ Multiplaza*<br>▪ Cafetería básica</div>
</div>
<h2 style="font-size:24px">Las 3 incluyen traslado local y asesoría en trámites.</h2>""",
  fine="*Multiplaza: se usa en agencias Gayosso del país de su misma categoría o inferior.")

s('nichos_madera_cristal.jpg', """<span class="tag">LA MÁS SOLICITADA</span>
<h1>2 servicios <b>+ nicho de regalo</b></h1>
<h2>2 Previsión Gayosso Esencial Pro + nicho para 2 urnas en Mausoleo Nogalar</h2>
<div class="price">$1,816<small>/mes</small></div>
<h2 style="margin-top:10px">48 meses con tarjeta de crédito · sin enganche</h2>
<div class="box"><p>De contado: <b>$72,016</b></p><p class="t">Precio de lista $128,600</p></div>""",
  blur=5, fine=FINE)

s('sala_catafalco_frente.jpg', """<span class="tag">PROMOCIÓN 2 + 1</span>
<h1>Contrate 2 y <b>el 3er servicio es de regalo</b></h1>
<h2>3 servicios Previsión Gayosso <b>Universal Pro</b></h2>
<div class="price">$2,514<small>/mes</small></div>
<h2 style="margin-top:10px">por los 3 servicios · 48 meses con tarjeta de crédito</h2>
<div class="box"><p>De contado: <b>$99,685</b> o 3 pagos de <b>$33,225</b></p><p class="t">Precio de lista $186,900 · 2 servicios a lista costarían $124,600</p></div>""",
  fine=FINE)

s('fachada_noche_sin_texto.jpg', """<span class="tag">PROMOCIÓN 2 + 1</span>
<h1>La categoría más completa: <b>Premier Pro</b></h1>
<h2>3 servicios · el 3º de regalo · Sala Premier y Multiplaza*</h2>
<div class="price">$3,321<small>/mes</small></div>
<h2 style="margin-top:10px">por los 3 servicios · 48 meses con tarjeta de crédito</h2>
<div class="box"><p>De contado: <b>$131,687</b></p><p class="t">Precio de lista $246,900 · 2 servicios a lista costarían $164,600</p></div>""",
  blur=5, fine="*Multiplaza: agencias Gayosso de su categoría o inferior. " + FINE)

s('nichos_madera_cristal.jpg', """<img class="g" src="logo_g_blanco.png">
<h1>Un lugar propio, <b>a perpetuidad</b></h1>
<h2>Nichos en el Mausoleo de Capillas Marianas Nogalar</h2>
<div class="grid">
<div class="row"><h3>2 urnas<span>Nivel superior</span></h3><div class="v">de contado<b>$25,600</b>o 36 × $818</div></div>
<div class="row"><h3>4 urnas<span>Nivel superior</span></h3><div class="v">de contado<b>$51,200</b>o 36 × $1,637</div></div>
<div class="row"><h3>Familiar 8 urnas<span>Nivel medio</span></h3><div class="v">de contado<b>$179,720</b>o 48 × $4,533</div></div>
</div>""", blur=9, pos='left',
  fine="Mensualidades con tarjeta de crédito. Cuota anual de mantenimiento y conservación aparte. " + FINE)

s('fachada_jardineras.jpg', """<img class="logo" style="width:240px" src="logo_pf_blanco.png">
<h1>¿Cómo aparto <b>mi plan?</b></h1>
<div class="steps">
<div class="step"><i>1</i><div><b>Folio</b> con su correo e INE. Sin pago ni compromiso: le respeta el precio 30 días.</div></div>
<div class="step"><i>2</i><div><b>Visite Nogalar</b> con su folio, en el horario de su cita.</div></div>
<div class="step"><i>3</i><div><b>Firma electrónica</b> desde su celular, en menos de 5 minutos.</div></div>
</div>
<div class="btn">💬 Escríbame por WhatsApp</div>
<h2 style="font-size:22px">Valide mi registro como asesor oficial:<br>gayossocatrinas.com/951848-2</h2>""", blur=6)

for i, (foto, body, blur, pos, fine) in enumerate(slides, 1):
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url('{F}{foto}');--b:{blur}px;background-position:{pos}"></div><div class="sh"></div>
<div class="n">{i}/{len(slides)}</div>
<div class="c">{body}</div>{f'<div class="fine">{fine}</div>' if fine else ''}{BAND}</body></html>"""
    open(f's{i}.html', 'w').write(html)
print(len(slides), 'slides')
