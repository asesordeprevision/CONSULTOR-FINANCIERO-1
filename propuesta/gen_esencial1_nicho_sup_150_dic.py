# 1 Esencial Pro + nicho chico 2 urnas SUP (Nogalar 827291 + 827302, paquete 20%), formato "150 años". Sin decir 'regalo' (regla 1 servicio + nicho).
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
rows=[('l','Precio de lista (Esencial $48,300 + nicho $32,000)','<s>$80,300</s>','36 × $2,232.34','—'),
 ('s','💳 T. crédito 36 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','36 × $1,643.00','$589.34 menos al mes · menos de $55 diarios','$21,199 (26%)'),
 ('','📅 35 meses · enganche 20%','$10,920.80 + 35 × $1,244.97','precio $54,604','$25,696 (32%)'),
 ('','💵 3 exhibiciones al precio de contado','3 × $17,128.95','precio $51,392','$28,908 (36%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$51,392','servicio $30,912 + nicho $20,480','$28,908 (36%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Sábado 12 de diciembre de 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Servicio funerario y lugar de descanso en un solo plan</div><div class="b" style="font-size:42px">Esencial Pro + <span>nicho 2 urnas</span></div><div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Mausoleo Nogalar</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Su servicio incluye</b>Sala de velación Estándar 24 h (20 personas) · ataúd metálico cat. Esencial · urna de madera · embalsamado y arreglo estético · cafetería básica · traslados locales · <b>Ambivalente:</b> al momento se elige inhumación o cremación</div>
<div><b class="t">Su nicho incluye</b>Construcción del nicho chico · 2 espacios para urnas a perpetuidad · 2 ceremonias de depósito de cenizas<br><b>Precio congelado · sin intereses · 100% transferible · 5 días hábiles para cancelar</b></div></div></div>
<div class="tbl"><div class="h">TODAS LAS FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">⚱️ De contado, por solo $3,092 más que el servicio solo a precio de lista ($48,300), se lleva también su nicho a perpetuidad</div><div class="s">Beneficio de preventa con tarjeta de crédito: Certificado Vacacional Royal Holiday (tarifa regular $24,995; cuota de reservación desde $3,999)</div></div>
<div class="hl" style="background:#eef6ee;border-color:#2e7d32"><div class="t" style="color:#1b5e20">👨‍👩 ¿Son 2 personas? 2 Esencial Pro + nicho de regalo: desde 48 × $1,816.24 o $72,016 de contado (solo $20,624 más y un servicio adicional)</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta precio de preventa <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (MIN1/FCN1), paquete integral claves 827291 + 827302; precios sujetos a confirmación en su folio y a disponibilidad. Uso del paquete: 50% / 75% / 100% pagado. No incluye: mantenimiento anual del nicho ($1,150) y conservación ($900) desde los 6 meses o al primer uso; derechos y trámites, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('esencial1_nicho_sup_150_nogalar_dic.html','w').write(H)
