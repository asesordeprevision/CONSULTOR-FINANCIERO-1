# 2 Universal Pro + nicho chico 2 urnas SUP de regalo (Nogalar 827291x2 + 827302), TODOS los planes del Cotizador, formato "150 años"
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.jt{display:flex;gap:10px}
.jt .ph{width:300px;border-radius:12px;overflow:hidden;position:relative}
.jt .ph img{width:100%;height:100%;object-fit:cover}
.jt .ph .lb{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:bold;padding:16px 8px 6px;text-align:center}
.jt .tb{flex:1}
.tbl td,.tbl th{padding:2px 8px}
.tbl table{font-size:14px}
.tbl td.m{font-size:19px}
.tbl table{font-size:16px}
.tbl td,.tbl th{padding:10px 10px}
.hero .a{font-size:17px}
.inc2>div{padding:6px 10px;font-size:12.5px}
.hl .t{font-size:17px}
'''
rows=[('l','Precio de lista (2 Universal $124,600 + nicho $32,000)','<s>$156,600</s>','36 × $4,353.48','—'),
 ('s','💳 T. crédito 48 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','48 × $2,211.69','menos de $73 diarios por todo','$50,269 (32%)'),
 ('','💳 T. crédito 36 meses sin enganche','36 × $2,803.64','$1,549.84 menos al mes que lista','$55,750 (36%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$87,696','$34,888 por servicio + nicho $17,920','$68,904 (44%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Protección completa para 2 integrantes de su familia</div><div class="b" style="font-size:42px">2 Universal Pro + <span>¡nicho de regalo!</span></div><div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Mausoleo Nogalar</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Cada servicio incluye</b>Sala de velación Estándar 24 h (40 personas) · ataúd de <b>metal o madera</b> cat. Universal · urna de madera cat. Universal · embalsamado y arreglo estético · cafetería básica · traslados locales · <b>Ambivalente:</b> al momento se elige inhumación o cremación</div>
<div><b class="t">Su nicho incluye</b>Construcción del nicho chico · 2 espacios para urnas a perpetuidad · 2 ceremonias de depósito de cenizas<br><b>Precio congelado · sin intereses · 100% transferible · 5 días hábiles para cancelar</b></div></div></div>
<div class="tbl"><div class="h">TODAS LAS FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🎁 Los 2 Universal a lista cuestan $124,600: en TODAS las opciones paga menos · ¡nicho de regalo!</div><div class="s">A 48 meses paga <b>$302 menos al mes</b> que Universal 2+1 ($2,514.06) y en lugar del 3er servicio se lleva su <b>lugar de descanso a perpetuidad</b></div><div class="s">Con tarjeta de crédito, además: Certificado Vacacional Royal Holiday (tarifa regular $24,995; cuota de reservación desde $3,999)</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta precio y regalo <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (MIN1/FCN1), claves 827292 ×2 + 827302; precios sujetos a confirmación en su folio y a disponibilidad. Uso del paquete: 50% / 75% / 100% pagado. No incluye: mantenimiento anual del nicho ($1,150) y conservación ($900) desde los 6 meses o al primer uso; derechos y trámites, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('universal2_nicho_sup_150_nogalar_dic.html','w').write(H)
