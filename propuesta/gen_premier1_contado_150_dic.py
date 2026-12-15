# 1 Premier Pro Nogalar (827294) enfocado en CONTADO, formato "150 años". Base: gen_esencial1_nicho_sup_150_dic.py (CSS)
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.jt{display:flex;gap:10px}
.jt .ph{width:300px;border-radius:12px;overflow:hidden;position:relative}
.jt .ph img{width:100%;height:100%;object-fit:cover}
.jt .ph .lb{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:bold;padding:16px 8px 6px;text-align:center}
.jt .tb{flex:1}
.tbl td,.tbl th{padding:3px 8px}
.tbl table{font-size:14.5px}
.tbl td.m{font-size:17px}
.hero .a{font-size:17px}
.inc2>div{padding:7px 10px;font-size:13px}
.hl .t{font-size:17px}
.big{display:flex;align-items:center;justify-content:center;gap:22px;background:linear-gradient(135deg,#1b5e20,#2e7d32);color:#fff;border-radius:14px;padding:12px 16px;border:3px solid #c9a227}
.big .l{font-size:22px;text-decoration:line-through;opacity:.75}
.big .p{font-size:58px;font-weight:900;color:#ffe082;line-height:1}
.big .x{font-size:16px;line-height:1.3}
'''
rows=[('l','Precio de lista (36 meses)','<s>$82,300.01</s>','36 × $2,287.94','—'),
 ('s','💵 Contado en una sola exhibición <span class="tg">MAYOR AHORRO</span>','$52,672','listo para usarse desde el día 15','$29,628 (36%)'),
 ('s','🗓️ Contado diferido','1ª mensualidad hoy','y 55 días para liquidar al precio de contado','$29,628 (36%)'),
 ('','📅 12 meses · enganche 15%','$8,394.60 + 11 × $4,326.02','precio $55,964','$26,336 (32%)'),
 ('','💳 T. crédito 48 meses sin enganche','48 × $1,494.44','si prefiere mensualidades','$10,452 (13%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:8px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Martes 15 de diciembre</div></div></div>
<div class="rib">⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · en enero aplica precio nuevo</small></div>
<div class="hero"><div class="a">La categoría más completa de Gayosso, resuelta de una vez</div><div class="b" style="font-size:44px">Premier Pro · <span>de contado</span></div><div class="c">1 servicio · Ambivalente · Multiplaza</div></div>
<div class="big"><div class="l">$82,300.01</div><div class="p">$52,672</div><div class="x">Ahorra <b>$29,628 (36%)</b><br>pago único · precio congelado<br>sin intereses ni mensualidades</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/sala_catafalco_plantas.jpg"><div class="lb">Capillas Marianas San Nicolás</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Su servicio Premier Pro incluye</b>Sala de velación Premier 24 h (60 personas) · ataúd de lujo de metal o madera cat. Premier · urna de madera cat. Premier · ataúd de presentación · embalsamado y arreglo estético · cafetería básica · traslados locales · 1 copia del acta de defunción</div>
<div><b class="t">Ventajas de su plan</b><b>Ambivalente:</b> al momento se elige inhumación o cremación · <b>Multiplaza:</b> válido en agencias Gayosso del país de su categoría o inferior · 100% transferible · 5 días hábiles para cancelar</div></div></div>
<div class="tbl"><div class="h">FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">💵 ¿Por qué de contado? Un servicio individual se usa con el 100% pagado: de contado queda listo desde el día 15 y ahorra $19,176 frente a 48 meses</div><div class="s">¿No tiene el monto hoy? Con el contado diferido paga la 1ª mensualidad y liquida en 55 días, respetándole el precio de contado</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita · L–V 9:00–16:00 · sáb 9:00–13:00</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta el precio de contado <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular y paga de contado o con contado diferido</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), clave 827294; precios sujetos a confirmación en su folio. Contado diferido: monto de la 1ª mensualidad según Cotizador. No incluye: derechos y trámites, flores, oficios religiosos, traslados foráneos, embalsamamiento clínico. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio. Multiplaza: agencias del mismo tipo o inferior.</div>
</div></body></html>'''
open('premier1_contado_150_nogalar_dic.html','w').write(H)
