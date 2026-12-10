# Publicaciones de feed Instagram 11–31 dic 2026 (1080x1350). Reutiliza el estilo del carrusel del 8-dic.
# Uso: python3 gen.py && for f in *.html; do node ../../render.js $PWD/$f $PWD/${f%.html}.png 1080 1350; done
src = open('../carrusel_dic/gen.py').read().split('slides = []')[0]
exec(src)
L = '../carrusel_dic/'
BAND = BAND.replace('src="logo_g_blanco.png"', f'src="{L}logo_g_blanco.png"')
BAND_SIN = BAND.replace('Preventa<br>Nogalar', 'Previsión<br>Familiar')
G = f'<img class="g" src="{L}logo_g_blanco.png">'
PF = f'<img class="logo" style="width:240px" src="{L}logo_pf_blanco.png">'
EXTRA = """.chk div{font-size:33px}.no div{border-left-color:#c9564e}.no b{color:#ffb3ab}
.q{font-size:44px;line-height:1.35;margin-top:36px;text-shadow:0 2px 10px rgba(0,0,0,.6)}"""
posts = {}
def p(name, foto, body, blur=7, pos='center', fine='', band=None):
    posts.setdefault(name, []).append((foto, body, blur, pos, fine, band or BAND))

# 02 · Qué incluye / qué no (11-dic)
p('p02', 'sala_catafalco_frente.jpg', f"""{PF}<h1>¿Qué incluye un plan de previsión Gayosso… <b>y qué NO?</b></h1>
<h2>Lo que conviene saber antes de firmar</h2><h2 style="margin-top:70px;font-weight:700">Deslice →</h2>""", blur=5, band=BAND_SIN)
p('p02', 'sala_amplia_sillones.jpg', f"""{G}<h1>✔ <b>SÍ incluye</b></h1><div class="list chk">
<div>Asesoría en trámites</div><div>Traslado local a la funeraria y al destino final</div>
<div>Embalsamamiento y arreglo estético</div><div>Sala de velación y cafetería básica</div>
<div>Ataúd (o de presentación si elige cremación) y <b>urna</b></div></div>""", band=BAND_SIN)
p('p02', 'lobby.jpg', f"""{G}<h1>✖ <b>NO incluye</b></h1><div class="list no">
<div>Flores y esquela</div><div>Sacerdote y oficios religiosos</div><div>Pago de derechos y actas</div>
<div>Traslados foráneos</div><div>Embalsamamiento clínico</div></div>""", band=BAND_SIN)
p('p02', 'olivo_duela.jpg', f"""{G}<h1><b>Importante</b></h1>
<div class="box"><p>Gayosso le <b>asesora</b> en los trámites, pero la gestión y el pago de los derechos gubernamentales corren por cuenta de la familia.</p></div>
<p class="q">Le explico todo <b style="color:#f3d27a">antes de firmar</b>, para que no haya sorpresas.</p>""", band=BAND_SIN)
p('p02', 'fachada_jardineras.jpg', f"""{PF}<h1>¿Quiere ver qué incluye <b>cada categoría?</b></h1>
<h2>Esencial Pro · Universal Pro · Premier Pro</h2><div class="btn">💬 Escríbame por WhatsApp</div>""", blur=5, band=BAND_SIN)

# 03 · Nichos (15-dic)
FN = "Precios de preventa de diciembre 2026 con tarjeta de crédito, sujetos a disponibilidad. Cuota anual de mantenimiento y conservación aparte."
p('p03', 'nichos_madera_cristal.jpg', f"""{PF}<h1>Nichos en la nueva <b>Capillas Marianas Nogalar</b></h1>
<h2>Un lugar propio y digno para su familia</h2><h2 style="margin-top:70px;font-weight:700">Deslice →</h2>""", blur=3)
p('p03', 'nichos_madera_cristal.jpg', f"""{G}<h1>¿Qué es un <b>nicho?</b></h1>
<div class="box"><p>Un espacio en muro, dentro de un mausoleo, donde se depositan las <b>cenizas</b>.</p></div>
<div class="box"><p>Es de uso <b>a perpetuidad</b>: es de su familia para siempre.</p></div>""", blur=10)
p('p03', 'nichos_madera_cristal.jpg', f"""{G}<h1>Nicho para <b>2 urnas</b></h1><h2>Ideal para pareja · nivel superior</h2>
<div class="price">$25,600</div><h2>de contado</h2>
<div class="box"><p>o <b>36 × $818.43</b> con tarjeta de crédito</p><p class="t">Precio de lista $32,000</p></div>""", blur=9, fine=FN)
p('p03', 'nichos_madera_cristal.jpg', f"""{G}<h1>Para toda la <b>familia</b></h1><div class="grid">
<div class="row"><h3>4 urnas<span>Nivel superior · $12,800 por lugar</span></h3><div class="v">de contado<b>$51,200</b>o 36 × $1,636.86</div></div>
<div class="row"><h3>Familiar 8 urnas<span>Nivel medio</span></h3><div class="v">de contado<b>$179,720</b>o 48 × $4,532.54</div></div></div>""", blur=9, fine=FN)
p('p03', 'fachada_dia_letras.jpg', f"""{G}<h1>Nivel <b>superior, medio o inferior</b></h1>
<h2>El nivel medio queda a la altura de la vista.</h2>
<div class="box"><p>Visitas con <b>cita y folio apartado</b> (solo INE y correo, sin pago ni compromiso).</p></div>
<div class="btn">💬 Pida su cotización</div>""", blur=5, fine=FN)

# 05 · 2 Esencial + nicho (17-dic)
p('p05', 'fachada_dia_letras.jpg', """<span class="tag">PREVENTA NOGALAR</span>
<h1>2 servicios funerarios <b>+ nicho para 2 urnas de regalo</b></h1>
<h2>2 Previsión Gayosso Esencial Pro · Mausoleo Nogalar</h2>
<div class="price">$1,816<small>/mes</small></div>
<h2 style="margin-top:10px">48 meses sin intereses con tarjeta de crédito · sin enganche</h2>
<div class="box"><p>De contado: <b>$72,016</b></p><p class="t">Precio de lista $128,600 · precio congelado</p></div>""", blur=4, fine=FINE)

# 06 · Universal 2+1 (18-dic)
p('p06', 'sala_catafalco_frente.jpg', """<span class="tag">PROMOCIÓN 2 + 1</span>
<h1>Contrate 2 y <b>el 3º es de regalo</b></h1>
<h2>3 servicios Previsión Gayosso <b>Universal Pro</b> · el 3º es 100% transferible</h2>
<div class="price">$2,514<small>/mes</small></div>
<h2 style="margin-top:10px">por los 3 servicios · 48 meses sin intereses con tarjeta de crédito</h2>
<div class="box"><p>De contado: <b>$99,685</b></p><p class="t">Precio de lista $186,900 · 2 servicios a lista costarían $124,600</p></div>""", fine=FINE)

# 07 · Navidad (22-dic)
p('p07', 'olivo_duela.jpg', f"""{G}<h1 style="font-size:76px">Esta Navidad,<br><b>regale tranquilidad</b></h1>
<p class="q">El mejor regalo para su familia es no dejarles decisiones difíciles.</p>
<h2 style="margin-top:60px">Le deseo una Navidad en paz junto a los suyos. 🕊️</h2>""", blur=4, band=BAND_SIN)

# 08 · 5 protecciones (23-dic)
p('p08', 'fachada_noche_sin_texto.jpg', f"""{PF}<h1><b>5 protecciones</b> que tiene su contrato de previsión</h1>
<h2>Y que pocos le explican</h2><h2 style="margin-top:70px;font-weight:700">Deslice →</h2>""", blur=4, band=BAND_SIN)
p('p08', 'sala_amplia_sillones.jpg', f"""{G}<div class="list">
<div><b>1. Precio congelado.</b> El monto no puede subir sin su consentimiento por escrito.</div>
<div><b>2. Sin intereses.</b> Pagando a tiempo, no hay cargos extra.</div></div>""", band=BAND_SIN)
p('p08', 'lobby.jpg', f"""{G}<div class="list">
<div><b>3. 5 días hábiles</b> para cancelar con devolución íntegra.</div>
<div><b>4. Pagos anticipados</b> sin penalización.</div></div>""", band=BAND_SIN)
p('p08', 'olivo_duela.jpg', f"""{G}<div class="list">
<div><b>5. Protección del titular.</b> Si fallece antes de terminar de pagar, Gayosso condona el saldo de su propio servicio.</div></div>
<h2 style="font-size:24px">Requisitos: ir al corriente, 25% pagado, 90 días desde la firma y tener 18 a 60 años al firmar.</h2>""", band=BAND_SIN)
p('p08', 'fachada_jardineras.jpg', f"""{PF}<h1>Además: <b>100% transferible</b></h1>
<h2>Usted decide qué familiar usa cada servicio.</h2><div class="btn">💬 ¿Dudas? Escríbame</div>""", blur=5, band=BAND_SIN)

# 09 · Propósito 2027 (29-dic)
p('p09', 'olivo_duela.jpg', f"""{PF}<h1>Propósito 2027:<br><b>deje en orden 3 cosas</b> por su familia</h1>
<h2 style="margin-top:70px;font-weight:700">Deslice →</h2>""", blur=4, band=BAND_SIN)
p('p09', 'sala_catafalco_candeleros.jpg', f"""{G}<div class="list">
<div><b>1. El servicio funerario.</b> Elija hoy la categoría. Con el plan Ambivalente, inhumación o cremación se decide después.</div></div>""", band=BAND_SIN)
p('p09', 'nichos_madera_cristal.jpg', f"""{G}<div class="list">
<div><b>2. El lugar de descanso.</b> Un nicho, gaveta o jardín propio evita buscar y pagar en el momento más difícil.</div>
<div><b>3. Sus beneficiarios.</b> Designe y actualice quién usará cada servicio.</div></div>""", blur=9, band=BAND_SIN)
p('p09', 'fachada_dia_letras.jpg', f"""{PF}<h1>Empiece el año con esa <b>tranquilidad</b></h1>
<h2>¿Ya tiene un contrato antiguo? Le ayudo a revisar qué cubre, sin costo.</h2><div class="btn">💬 Escríbame por WhatsApp</div>""", blur=5, band=BAND_SIN)

# 11 · Gracias 2026 (31-dic)
p('p11', 'fachada_noche_sin_texto.jpg', f"""{PF}<h1 style="font-size:70px">Gracias por su <b>confianza en 2026</b></h1>
<p class="q">Que el 2027 llegue con salud y paz para su familia. 🕊️</p>
<h2 style="margin-top:50px">Abraham Cutipa · Asesor de Previsión Gayosso</h2>""", blur=3, band=BAND_SIN)

for name, sl in posts.items():
    for i, (foto, body, blur, pos, fine, band) in enumerate(sl, 1):
        n = f'<div class="n">{i}/{len(sl)}</div>' if len(sl) > 1 else ''
        html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body>
<div class="bg" style="background-image:url('{F}{foto}');--b:{blur}px;background-position:{pos}"></div><div class="sh"></div>
{n}<div class="c">{body}</div>{f'<div class="fine">{fine}</div>' if fine else ''}{band}</body></html>"""
        open(f'{name}_{i}.html', 'w').write(html)
print({k: len(v) for k, v in posts.items()})
