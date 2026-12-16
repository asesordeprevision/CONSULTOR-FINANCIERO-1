# 2 Esencial Pro + nicho chico 2 urnas SUP de regalo (Nogalar 827291x2 + 827302), TODOS los planes del Cotizador, formato "150 años"
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.jt{display:flex;gap:10px}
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
rows=[('l','Precio de lista (2 Esencial Pro · $48,300 c/u)','<s>$96,600</s>','36 × $2,685.48','—'),
 ('s','💳 T. crédito 48 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','48 × $1,559.20','menos de $26 diarios por persona','$21,638 (22%)'),
 ('','💳 T. crédito 36 meses sin enganche','36 × $1,976.51','$708.97 menos al mes que lista','$25,502 (26%)'),
 ('','🏦 Débito 35 meses · enganche 15%','$9,853.20 + 35 × $1,596.22','domiciliado a su tarjeta de débito','$30,912 (32%)'),
 ('','📅 35 meses · enganche 20%','$13,137.60 + 35 × $1,497.69','precio $65,688','$30,912 (32%)'),
 ('','📅 24 meses · enganche 15%','$9,853.20 + 23 × $2,423.89','precio $65,688','$30,912 (32%)'),
 ('','📅 12 meses · enganche 15%','$9,853.20 + 11 × $5,077.68','precio $65,688','$30,912 (32%)'),
 ('','💵 3 exhibiciones al precio de contado','3 × $20,605.94','precio $61,824','$34,776 (36%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$61,824','$30,912 por servicio','$34,776 (36%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Plan para papá y mamá</div><div class="b" style="font-size:42px">2 Esencial Pro · <span>uno para cada uno</span></div><div class="c">Servicio funerario completo para los dos · precio de preventa 2026 hasta el 31 de diciembre</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/sala_catafalco_plantas.jpg"><div class="lb">Salas de velación · Nogalar</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Cada servicio incluye</b>Sala de velación Estándar 24 h (20 personas) · ataúd metálico cat. Esencial · urna de madera · embalsamado y arreglo estético · cafetería básica · traslados locales · <b>Ambivalente:</b> al momento se elige inhumación o cremación</div>
<div><b class="t">Sus derechos de contrato</b>Uso con enganche 20%: 1er servicio desde el pago 14 · protección del titular desde el pago 3 (+90 días) · pagos anticipados sin penalización<br><b>Precio congelado · sin intereses · 100% transferible · 5 días hábiles para cancelar</b></div></div></div>
<div class="tbl"><div class="h">TODAS LAS FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">¿Algún familiar más? Universal Pro 2 + 1: 3 servicios por $955 más al mes (48 m)</div><div class="s">Ataúd de metal o madera, sala de 40 personas y el 3er servicio de regalo. Con tarjeta de crédito: Certificado Vacacional Royal Holiday (tarifa regular $24,995; cuota de reservación desde $3,999)</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta el precio <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (MIN1/FCN1), clave 827291 ×2; precios sujetos a confirmación en su folio y a disponibilidad. Uso: 1er servicio al 50% pagado, 2º al 100%. Protección del titular: al corriente, 25% pagado, 90 días y 18–60 años al firmar. No incluye: derechos y trámites, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('esencial2_papa_mama_150_nogalar_dic.html','w').write(H)
