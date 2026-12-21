# Premier Pro 2+1 Nogalar (827294 x3): detalle de lo que incluye, formato "150 años". Base CSS: esencial2_nicho_2zonas_150_nogalar_dic.html
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
g150=s[s.index('<div class="g150">'):s.index('<div class="cita">')]
head=s[:s.index('</style>')]+'''
.sec{border:3px solid #c9a24a;border-radius:14px;overflow:hidden}
.sec .h{background:#b8892f;color:#fff;font-weight:bold;font-size:16px;padding:5px;text-align:center;letter-spacing:1px}
.prod{display:flex;gap:8px;padding:8px}
.prod .c{flex:1;text-align:center;font-size:12.5px;line-height:1.25;color:#333}
.prod .c .im{height:112px;border-radius:10px;overflow:hidden;background:#f3efe6;border:1px solid #e6dcc4}
.prod .c img{width:100%;height:100%;object-fit:contain}
.prod .c b{display:block;color:#1f5f2a;font-size:13.5px;margin-top:3px}
.amb{display:flex;gap:8px;padding:0 8px 8px}
.amb div{flex:1;background:#fff8e1;border-radius:10px;padding:6px 8px;font-size:13px;line-height:1.3}
.amb b{color:#6b4c10}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:7px}
.grid div{background:#eef6ef;border-radius:10px;padding:6px 10px;font-size:13px;line-height:1.3}
.grid b{color:#1f5f2a;font-size:14px}
.px{display:flex;gap:8px}
.px div{flex:1;background:#eef6ef;border:2px solid #2e7d32;border-radius:10px;text-align:center;padding:5px 4px;font-size:12.5px;line-height:1.25}
.px div.g{background:#fff8e1;border-color:#c9a24a}
.px b{display:block;font-size:19px;color:#1f5f2a}
.px s{color:#999}
'''
H=head+'''</style></head><body><div class="wrap" style="gap:8px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Lunes 21 de diciembre</div></div></div>
<div class="rib">⏳ PRECIO DE PREVENTA 2026 · ÚLTIMO DÍA: JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días</small></div>
<div class="hero"><div class="a">La categoría más completa de Gayosso, para 3 de su familia</div><div class="b" style="font-size:44px">Premier Pro 2 + 1 · <span>¡el 3º de regalo!</span></div><div class="c">Esto es lo que recibe <b>cada uno</b> de sus 3 servicios</div></div>
<div class="sec"><div class="h">LO QUE SE ENTREGA · CATEGORÍA PREMIER</div>
<div class="prod">
<div class="c"><div class="im"><img src="ataudes/celesti.jpg"></div><b>Ataúd de lujo</b>Inhumación · metal o madera (Celesti, Eternus)</div>
<div class="c"><div class="im"><img src="ataudes/eternus.jpg"></div><b>Metal o madera</b>cat. Premier, a elección</div>
<div class="c"><div class="im"><img src="ataudes/aztran_cr.jpg"></div><b>Ataúd de presentación</b>Cremación · de lujo para la velación (Aztran Cr, Sacrum Cr)</div>
<div class="c"><div class="im"><img src="ataudes/pacis.jpg"></div><b>Urna Premier</b>de madera para las cenizas (Pacis)</div>
</div>
<div class="amb"><div>⚱️ <b>Plan Ambivalente:</b> al momento su familia elige <b>inhumación o cremación</b>, sin pagar más. Se decide el día que se necesite, no hoy.</div><div>🏛️ <b>Sala Premier 24 h para 60 personas sentadas</b>, ecuménica: respeta toda creencia; si lo desean, se retiran imágenes religiosas.</div></div></div>
<div class="grid">
<div>🚐 <b>Traslados locales</b> a la funeraria y al cementerio, panteón o crematorio</div>
<div>💐 <b>Embalsamado y arreglo estético</b> (aseo, vestido y maquillaje)</div>
<div>☕ <b>Cafetería básica</b> de autoservicio durante la velación</div>
<div>📄 <b>1 copia del acta de defunción</b> (exclusivo de Premier)</div>
<div>📋 <b>Asesoría en trámites</b>: le orientamos paso a paso</div>
<div>📍 <b>Multiplaza:</b> red de 24 agencias Gayosso en México</div>
<div>🔁 <b>100% transferible:</b> usted designa y cambia usuarios sin costo</div>
<div>📝 <b>Anexo de beneficiarios</b> en cada contrato</div>
</div>
<div class="px">
<div><s>$246,900</s> · lista 3 servicios<b>36 × $6,863.82</b></div>
<div class="g">Tarjeta de crédito<b>48 × $3,321.14</b>sin enganche</div>
<div class="g">Enganche 20%<b>35 × $3,190.11</b>+ $27,983.40</div>
<div>Contado o 3 pagos<b>$131,686.58</b>$43,896 por persona</div>
</div>
<div class="hl"><div class="t" style="font-size:16.5px">✈️ Con tarjeta de crédito: Certificado Vacacional Royal Holiday · certificados limitados</div><div class="s" style="font-size:13px">4 días / 3 noches todo incluido · cuota de reservación desde $3,999 · 🔒 precio congelado y sin intereses pagando a tiempo</div></div>
'''+g150+'''<div class="cita"><div class="t">📅 Separe su cita con su correo electrónico</div><div class="s">Visitas con folio, en el horario de su cita · L–V 9:00–16:00 · sáb 9:00–13:00</div>
 <div class="stp"><div><b class="n">1</b>Su <b>correo</b>: separamos día y hora</div><div><b class="n">2</b>Su <b>INE</b>: validamos su folio · <b>sin pago ni compromiso</b></div><div><b class="n">3</b>Firma desde su celular o en la cita</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), clave 827294 ×3, promoción 3 Premier Pro; T. crédito por confirmar en su folio. NO incluye: derechos y trámites gubernamentales, flores, sacerdote y oficios religiosos, capilla (se contrata al momento si la familia la desea), traslados foráneos, embalsamamiento clínico, esquela. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia. Modelos sujetos a disponibilidad (misma especie y calidad o superior). Si Nogalar aún no abre, el servicio se da en Capillas Marianas. Certificado: titular, sujeto a disponibilidad y condiciones de Royal Holiday.</div>
</div></body></html>'''
open('premier2mas1_incluye_nogalar_21dic.html','w').write(H)
