# 22-dic: NICHO GRANDE 4 URNAS Nogalar, 3 niveles (827305 sup / 827306 med / 827307 inf), TODO confirmado con Cotizador 22/12/2026 MIN1. Formato "150 años".
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.wrap>*{flex-shrink:0}
.ph3{display:flex;gap:8px;height:150px}.ph3 div{flex:1;border-radius:10px;overflow:hidden;position:relative}.ph3 img{width:100%;height:100%;object-fit:cover}
.ph3 .lb{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(transparent,rgba(0,0,0,.8));color:#fff;font-weight:bold;font-size:14px;padding:16px 8px 5px;text-align:center}
.t3 table{width:100%;border-collapse:collapse;font-size:13.5px}
.t3 th{background:#1f5f2a;color:#fff;padding:4px 5px;font-size:14px;line-height:1.15}.t3 th small{display:block;font-weight:normal;font-size:11px;color:#f3e2b3}
.t3 th.md{background:#8a6a24}
.t3 td{padding:3px 5px;border-bottom:1px solid #e3dccb;text-align:center;line-height:1.15}
.t3 td:first-child{text-align:left;font-weight:bold;color:#333;font-size:13px}
.t3 td.m{font-weight:bold;color:#1f5f2a;font-size:14.5px}
.t3 td.md{background:#faf4e3}
.t3 tr.l td{color:#888;font-weight:normal}.t3 tr.s td{background:#eef5ee}.t3 tr.s td.md{background:#f3ead0}
.t3 .h{font-size:15px;font-weight:bold;color:#1f5f2a;text-align:center;margin-bottom:2px}
.cs{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
.cs div{background:#f6f1e3;border-radius:8px;padding:4px 6px;font-size:11.3px;line-height:1.22}.cs b{display:block;font-size:12.3px;color:#1f5f2a}
.kh{font-size:14.5px;font-weight:bold;color:#1f5f2a;margin-bottom:-3px}
.g150{padding:3px 12px}.g150 img{height:46px}.g150 .t{font-size:16px}.g150 .s{font-size:11.5px}
.cita{padding:5px 14px}.cita .t{font-size:17px}.cita .s{font-size:12.5px}.cita .stp{margin-top:3px}.cita .stp div{padding:3px 6px;font-size:12px}.cita .stp b.n{display:inline;font-size:14px;margin-right:4px}
.top img{height:56px}.hl{padding:5px 12px}.hl .t{font-size:15.5px}.hl .s{font-size:12.5px}
.hero .b{font-size:36px}.hero .c{font-size:16px}
'''
M=lambda x:f'<td class="m">{x}</td>'
rows=[('l','Precio de lista','<s>$64,000</s><br><small>36 × $1,779.20</small>','<s>$86,405</s><br><small>36 × $2,402.06</small>','<s>$75,205</s><br><small>36 × $2,090.70</small>'),
 ('s','💵 Contado · mayor ahorro (20%)','$51,200','$69,124','$60,164'),
 ('','👥 Costo por lugar, de contado','$12,800','$17,281','$15,041'),
 ('','💵 3 exhibiciones','3 × $17,064.96','3 × $23,039.03','3 × $20,052.66'),
 ('','📅 12 meses · enganche 15%','$8,160<br>+ 11 × $4,205.12','$11,016.64<br>+ 11 × $5,677.24','$9,588.64<br>+ 11 × $4,941.35'),
 ('','📅 24 meses · enganche 15%','$8,160<br>+ 23 × $2,007.36','$11,016.64<br>+ 23 × $2,710.09','$9,588.64<br>+ 23 × $2,358.81'),
 ('s','📅 35 meses · enganche 15%','$8,160<br>+ 35 × $1,321.92','$11,016.64<br>+ 35 × $1,784.70','$9,588.64<br>+ 35 × $1,553.36'),
 ('','📅 35 meses · enganche 20%','$10,880<br>+ 35 × $1,240.32','$14,688.85<br>+ 35 × $1,674.53','$12,784.85<br>+ 35 × $1,457.47'),
 ('','💳 T. crédito 36 meses','36 × $1,636.86','36 × $2,209.89','36 × $1,923.44'),
 ('','💳 T. crédito 48 meses','48 × $1,291.26','48 × $1,743.31','48 × $1,517.34')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{x}</td><td class="m md">{y}</td><td class="m">{z}</td></tr>' for c,a,x,y,z in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:6px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">⏳ PREVENTA NOGALAR · PRECIOS 2026 SOLO HASTA EL JUEVES 31 ⏳<small>Folios limitados · cada nicho es una ubicación única: el que usted aparte ya no se ofrece a nadie más</small></div>
<div class="hero"><div class="b">Nicho para <span>4 urnas</span> · usted elige el lugar</div><div class="c">Mausoleo Nogalar, piso 5 · un solo lugar donde su familia se reúne a recordar, a perpetuidad</div></div>
<div class="ph3"><div><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Nichos de madera y cristal</div></div><div><img src="fotos_nogalar/fachada_noche_sin_texto.jpg"><div class="lb">Capillas Marianas San Nicolás</div></div><div><img src="fotos_nogalar/capilla_altar_cruz.jpg"><div class="lb">Capilla</div></div></div>
<div class="t3"><div class="h">ELIJA SU NIVEL · TODAS LAS FORMAS DE PAGO DESDE PRECIO DE LISTA</div><table><tr><th>Forma de pago</th><th>SUPERIOR<small>el más accesible</small></th><th class="md">MEDIO<small>a la altura de la vista</small></th><th>INFERIOR<small>el punto intermedio</small></th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🔓 Enganche desde 15% · usted decide cuánto: a mayor enganche, menor mensualidad</div><div class="s">✈️ <b>+ Certificado Vacacional Royal Holiday de obsequio</b> con tarjeta de crédito · <b>certificados limitados</b> · 4 días / 3 noches todo incluido (cuota de reservación desde $3,999) · 📝 Anexo de beneficiarios en su contrato</div></div>
<div class="kh">📜 Lo que debe saber de su nicho (contrato registrado ante PROFECO No. 3692-2022)</div>
<div class="cs">
<div><b>♾️ A perpetuidad</b>se paga una sola vez; al liquidar recibe su Título de Derecho de Uso a Perpetuidad</div>
<div><b>🏛️ Mientras Nogalar abre</b>si se necesita antes, hay nicho en Capillas Marianas y Gayosso reubica las urnas a Nogalar a su costo</div>
<div><b>🔧 Cuota anual</b>mantenimiento $1,700 + conservación $900, desde los 6 meses o el primer uso; estar al corriente protege su lugar</div>
<div><b>👨‍👩‍👧 Quién lo usa</b>usted designa a quién corresponde cada espacio y puede cambiarlo; puede ceder el contrato (10%)</div>
<div><b>🛡️ Protección del titular</b>si usted faltara antes de terminar, se condona su espacio (25% pagado, 90 días)</div>
<div><b>🔒 Precio congelado</b>sin intereses pagando a tiempo; pagos anticipados sin penalización</div>
<div><b>↩️ 5 días hábiles</b>para cancelar con devolución íntegra</div>
<div><b>🕊️ Incluye</b>construcción del nicho, 4 espacios para urnas de medida estándar y ceremonia de depósito de cenizas</div>
</div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · sin pago ni compromiso · su folio le aparta el lugar y el precio hasta 30 días</div>
 <div class="stp"><div><b class="n">🏛️ Elija su lugar en persona</b>Mié 23 9–16 · <b>jue 24 9–13</b> · sáb 26 9–13, con folio y cita</div><div><b class="n">💻 O en línea</b>Correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular</div><div><b class="n">⏰ Último día</b>para apartar a precio 2026: <b>jueves 31</b></div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Maus. Nogalar (MIN1), claves 827305 / 827306 / 827307, nicho grande zona mausoleo piso 5. Precios sujetos a confirmación en su folio y a disponibilidad de la ubicación. Certificado vacacional: titular del contrato, sujeto a disponibilidad y a las condiciones de Royal Holiday. No incluye: apertura y cierre del nicho, grabado de placa, derechos y trámites. La cuota anual se ajusta cada año sin exceder el INPC.</div>
</div></body></html>'''
open('nicho4_3niveles_150_nogalar_22dic.html','w').write(H)
