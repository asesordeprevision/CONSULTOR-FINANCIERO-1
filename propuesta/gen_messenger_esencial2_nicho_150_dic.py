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
rows=[('l','Precio de lista (2 Esencial $96,600 + nicho $32,000)','<s>$128,600</s>','36 × $3,575.08','—'),
 ('s','💳 T. crédito 48 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','48 × $1,816.24','menos de $61 diarios por todo','$41,281 (32%)'),
 ('','💳 T. crédito 36 meses sin enganche','36 × $2,302.35','$1,272.73 menos al mes que lista','$45,782 (36%)'),
 ('','🏦 Débito 36 meses sin enganche','36 × $2,427.48','domiciliado a su tarjeta de débito','$41,281 (32%)'),
 ('','📅 35 meses · enganche 15%','$11,477.55 + 35 × $1,859.36','precio $76,517','$52,083 (40%)'),
 ('','📅 35 meses · enganche 20%','$15,303.40 + 35 × $1,744.59','precio $76,517','$52,083 (40%)'),
 ('','📅 12 meses · enganche 15%','$11,477.55 + 11 × $5,914.76','precio $76,517','$52,083 (40%)'),
 ('','💵 3 exhibiciones al precio de contado','3 × $24,002.93','precio $72,016','$56,584 (44%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$72,016','$27,048 por servicio + nicho $17,920','$56,584 (44%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Gracias por su mensaje · así protege a 2 integrantes de su familia</div><div class="b" style="font-size:42px">2 Esencial Pro + <span>¡nicho de regalo!</span></div><div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Mausoleo Nogalar</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Cada servicio incluye</b>Sala de velación Estándar 24 h (20 personas) · ataúd metálico cat. Esencial · urna de madera · embalsamado y arreglo estético · cafetería básica · traslados locales · <b>Ambivalente:</b> al momento se elige inhumación o cremación</div>
<div><b class="t">Su nicho incluye</b>Construcción del nicho chico · 2 espacios para urnas a perpetuidad · 2 ceremonias de depósito de cenizas<br><b>Precio congelado · sin intereses · 100% transferible · 5 días hábiles para cancelar</b></div></div></div>
<div class="tbl"><div class="h">TODAS LAS FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🎁 Los 2 servicios a lista cuestan $96,600: en TODAS las opciones paga menos · ¡nicho de regalo!</div><div class="s">Con tarjeta de crédito, además: Certificado Vacacional Royal Holiday (tarifa regular $24,995; cuota de reservación desde $3,999)</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta precio y regalo <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w" style="font-size:22px">Messenger o WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (MIN1/FCN1), claves 827291 ×2 + 827302; precios sujetos a confirmación en su folio y a disponibilidad. Uso del paquete: 50% / 75% / 100% pagado. No incluye: mantenimiento anual del nicho ($1,150) y conservación ($900) desde los 6 meses o al primer uso; derechos y trámites, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('messenger_esencial2_nicho_150_dic.html','w').write(H)
