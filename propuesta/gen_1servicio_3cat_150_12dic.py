# 1 servicio, 3 categorías, Nogalar, formato "150 años" (Messenger)
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.cats{display:flex;gap:8px}
.cat{flex:1;border-radius:12px;background:#eef6ef;padding:7px 9px;font-size:12.5px;line-height:1.3;border:2px solid #cfe3d2}
.cat.p{background:#fff8e1;border-color:#c9a24a}
.cat .n{font-size:19px;font-weight:bold;color:#1f5f2a}
.cat.p .n{color:#8a6420}
.cat .im{display:flex;gap:4px;margin:4px 0}
.cat .im img{flex:1;width:0;height:78px;object-fit:contain;background:#fff;border-radius:6px}
.tbl table{font-size:14px}
.tbl td,.tbl th{padding:3px 8px;text-align:center}
.tbl td:first-child,.tbl th:first-child{text-align:left}
.tbl td.m{font-size:15.5px}
.tbl td.na{color:#aaa;font-weight:normal}
.tbl td.k{font-weight:bold;color:#c62828;font-size:12px}
'''
def c(x,cls='m'):
    return f'<td class="{cls}">{x}</td>' if x!='—' else '<td class="na">—</td>'
rows=[('l','Precio de lista','$48,300','$62,300','$82,300'),
 ('l','Mensualidad de lista (36 m)','36 × $1,342.74','36 × $1,731.94','36 × $2,287.94'),
 ('s','💳 T. crédito 48 meses','—','—','48 × $1,494.44'),
 ('s','💳 T. crédito 36 meses','36 × $1,111.79','36 × $1,434.05','36 × $1,894.41'),
 ('','🏦 Débito 36 meses','36 × $1,172.21','—','36 × $1,997.37'),
 ('','📅 12 meses · enganche 15%','$5,234.51 + 11 × $2,697.52','$6,354.60 + 11 × $3,274.74','$8,394.60 + 11 × $4,326.02'),
 ('','💵 3 exhibiciones','—','3 × $13,289.34','—'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$32,844','$39,872','$52,672'),
 ('a','Ahorro de contado vs lista','$15,456 (32%)','$22,428 (36%)','$29,628 (36%)')]
tr=''
for cl,a,*v in rows:
    if cl=='a': tr+=f'<tr class="s"><td><b>{a}</b></td>'+''.join(f'<td class="a">{x}</td>' for x in v)+'</tr>'
    else: tr+=f'<tr class="{cl}"><td>{a}</td>'+''.join(c(x) for x in v)+'</tr>'
H=head+'''</style></head><body><div class="wrap" style="gap:8px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Sábado 12 de diciembre de 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Gracias por su mensaje · si solo necesita proteger a 1 persona</div><div class="b" style="font-size:40px">1 servicio · <span>elija su categoría</span></div><div class="c">Las 3 son Ambivalentes: al momento se elige inhumación o cremación · 100% transferibles</div></div>
<div class="cats">
<div class="cat"><div class="n">ESENCIAL PRO</div><div class="im"><img src="ataudes/iter_pax.jpg"><img src="ataudes/oblatio.jpg"></div>Sala Estándar 24 h · <b>20 personas</b><br>Ataúd metálico cat. Esencial<br>Urna de madera para cremación<br>Embalsamado, arreglo estético y cafetería</div>
<div class="cat"><div class="n">UNIVERSAL PRO</div><div class="im"><img src="ataudes/legatum.jpg"><img src="ataudes/aural.jpg"></div>Sala Estándar 24 h · <b>40 personas</b><br>Ataúd de <b>metal o madera</b> cat. Universal<br>Urna de madera cat. Universal<br>Embalsamado, arreglo estético y cafetería</div>
<div class="cat p"><div class="n">PREMIER PRO ★</div><div class="im"><img src="ataudes/celesti.jpg"><img src="ataudes/pacis.jpg"></div><b>Sala Premier</b> 24 h · <b>60 personas</b><br>Ataúd y urna <b>de lujo</b> cat. Premier<br>1 copia de acta de defunción<br><b>Multiplaza:</b> agencias de su categoría o inferior</div>
</div>
<div class="tbl"><div class="h">FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Esencial</th><th>Universal</th><th>Premier</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">⬆️ Universal: +$322 al mes vs Esencial · Premier a 48 m: +$60 vs Universal a 36 m</div><div class="s">¿Son 2 personas? 2 Esencial Pro + nicho de 2 urnas de regalo desde 48 × $1,816.24 · Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta el precio <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w" style="font-size:22px">Messenger o WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), claves 827291 / 827292 / 827294; precios sujetos a confirmación en su folio. Esencial Pro: plazo máximo 36 meses. Servicio individual se usa con 100% pagado. No incluye: trámites y derechos gubernamentales, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('nogalar_1servicio_3cat_150_12dic.html','w').write(H)
