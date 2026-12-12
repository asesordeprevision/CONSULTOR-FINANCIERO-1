# Respuesta a leads del anuncio FRÍA 'Navidad 2+1 Nogalar' (Universal Pro 2+1, 827292 x3, FCN1 29-nov), formato 150 años
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.jt{display:flex;gap:10px;height:230px}
.jt .im2{display:flex;gap:6px;margin-top:5px}.jt .im2 img{height:62px;border-radius:6px;background:#fff}
.jt .ph{width:300px;border-radius:12px;overflow:hidden;position:relative}
.jt .ph img{width:100%;height:100%;object-fit:cover}
.jt .ph .lb{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:bold;padding:16px 8px 6px;text-align:center}
.jt .tb{flex:1}
.tbl td,.tbl th{padding:2px 8px}
.tbl table{font-size:14px}
.tbl td.m{font-size:16px}
.hero .a{font-size:17px}
.inc2>div{padding:6px 10px;font-size:12.5px}
.hl .t{font-size:17px}
'''
rows=[('l','Precio de lista (3 servicios · $62,300 c/u)','<s>$186,900</s>','36 × $5,195.82','—'),
 ('s','💳 T. crédito 48 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','48 × $2,514.06','menos de $28 diarios por persona','$66,032 (35%)'),
 ('','💳 T. crédito 36 meses sin enganche','36 × $3,186.93','$2,008.89 menos al mes que lista','$72,262 (39%)'),
 ('','💵 3 exhibiciones al precio de contado','3 × $33,225.01','precio $99,685','$87,215 (47%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$99,685','$33,228 por persona','$87,215 (47%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Sábado 12 de diciembre de 2026</div></div></div>
<div class="rib">🎄 REGALO DE NAVIDAD · HASTA EL 25 DE DICIEMBRE 🎄<small>Precios 2026 · preventa Capillas Marianas San Nicolás · su folio le respeta esta propuesta 30 días</small></div>
<div class="hero"><div class="a">Gracias por su mensaje · protección para 3 integrantes de su familia</div><div class="b" style="font-size:42px">2 Universal Pro + <span>¡el 3º de regalo!</span></div><div class="c">Previsión Gayosso Universal Pro · 3 servicios en un solo contrato</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/fachada_noche_sin_texto_vertical.jpg"><div class="lb">Capillas Marianas San Nicolás</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Cada servicio incluye</b>Sala de velación Estándar 24 h (40 personas) · ataúd de <b>metal o madera</b> cat. Universal · urna de madera · embalsamado y arreglo estético · cafetería básica · traslados locales · <b>Ambivalente:</b> al momento se elige inhumación o cremación<div class="im2"><img src="ataudes/legatum.jpg"><img src="ataudes/stella.jpg"><img src="ataudes/aural.jpg"></div></div>
<div><b class="t">¿Solo necesita 2?</b>El 3er servicio es <b>100% transferible</b>: usted designa a otro familiar (papás, hermanos, hijos) sin costo<br><b>Precio congelado · sin intereses · 100% transferible · 5 días hábiles para cancelar</b></div></div></div>
<div class="tbl"><div class="h">TODAS LAS FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🎁 2 servicios a lista cuestan $124,600: en todas las opciones paga menos ¡y el 3º es de regalo!</div><div class="s">Con tarjeta de crédito, además: Certificado Vacacional Royal Holiday (tarifa regular $24,995; cuota de reservación desde $3,999)</div></div>
<div class="hl" style="background:#eef6ee;border-color:#2e7d32"><div class="t" style="color:#1b5e20">⭐ ¿Alguien vive o viaja fuera? Premier Pro 2+1: desde 48 × $3,321.14 (+$807 al mes) · Sala Premier 60 personas, ataúd de lujo y Multiplaza</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta precio y regalo <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), clave 827292 ×3; precios sujetos a confirmación en su folio y a disponibilidad. Uso de los servicios: 50% / 75% / 100% pagado. Servicio en agencia Gayosso de su plaza (sin Multiplaza). No incluye: derechos y trámites, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('universal2mas1_navidad_150_nogalar.html','w').write(H)
