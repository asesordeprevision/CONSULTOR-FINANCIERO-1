# 2 servicios (Esencial) vs 2+1 (Universal/Premier), 3 categorías, Nogalar, formato "150 años" (Messenger)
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
rows=[('l','Precio de lista','$96,600 <small>(2)</small>','$186,900 <small>(3)</small>','$246,900 <small>(3)</small>'),
 ('l','Solo 2 servicios a lista','$96,600','$124,600','$164,600'),
 ('l','Mensualidad de lista (36 m)','36 × $2,685.48','36 × $5,195.82','36 × $6,863.82'),
 ('s','💳 T. crédito 48 meses','48 × $1,559.20','48 × $2,514.06','48 × $3,321.14'),
 ('s','💳 T. crédito 36 meses','36 × $1,976.51','36 × $3,186.93','36 × $4,210.02'),
 ('','🏦 Débito 35 m · enganche 15%','$9,853.20 + 35 × $1,596.22','—','—'),
 ('','📅 12 meses · enganche 15%','$9,853.20 + 11 × $5,077.68','—','—'),
 ('','💵 3 exhibiciones','3 × $20,605.94','3 × $33,225.01','—'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$61,824','$99,685','$131,687'),
 ('a','Ahorro de contado vs lista','$34,776 (36%)','$87,215 (47%)','$115,213 (47%)')]
tr=''
for cl,a,*v in rows:
    if cl=='a': tr+=f'<tr class="s"><td><b>{a}</b></td>'+''.join(f'<td class="a">{x}</td>' for x in v)+'</tr>'
    else: tr+=f'<tr class="{cl}"><td>{a}</td>'+''.join(c(x) for x in v)+'</tr>'
H=head+'''</style></head><body><div class="wrap" style="gap:8px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Usted necesita proteger a 2 personas</div><div class="b" style="font-size:38px">2 servicios · <span>¡o el 3º de regalo!</span></div><div class="c">En Universal y Premier paga menos que 2 a lista y se lleva 3 · el 3º es 100% transferible</div></div>
<div class="cats">
<div class="cat"><div class="n">ESENCIAL PRO · 2</div><div class="im"><img src="ataudes/iter_pax.jpg"><img src="ataudes/oblatio.jpg"></div>Sala Estándar 24 h · <b>20 personas</b><br>Ataúd metálico cat. Esencial<br>Urna de madera para cremación<br>Embalsamado, arreglo estético y cafetería</div>
<div class="cat"><div class="n">UNIVERSAL PRO · 2+1</div><div class="im"><img src="ataudes/legatum.jpg"><img src="ataudes/aural.jpg"></div>Sala Estándar 24 h · <b>40 personas</b><br>Ataúd de <b>metal o madera</b> cat. Universal<br>Urna de madera cat. Universal<br>Embalsamado, arreglo estético y cafetería</div>
<div class="cat p"><div class="n">PREMIER PRO · 2+1 ★</div><div class="im"><img src="ataudes/celesti.jpg"><img src="ataudes/pacis.jpg"></div><b>Sala Premier</b> 24 h · <b>60 personas</b><br>Ataúd y urna <b>de lujo</b> cat. Premier<br>1 copia de acta de defunción<br><b>Multiplaza:</b> agencias de su categoría o inferior</div>
</div>
<div class="tbl"><div class="h">FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Esencial · 2 serv.</th><th>Universal · 3 serv.</th><th>Premier · 3 serv.</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🎁 ¿Solo necesita 2? El 3º de regalo queda para otro familiar</div><div class="s">Usted decide después quién lo usa, sin costo · Universal: +$955/mes vs 2 Esencial (48 m) · Premier: +$807/mes vs Universal · Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta el precio <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), claves 827291 ×2 / 827292 ×3 / 827294 ×3; precios sujetos a confirmación en su folio. Uso antes de liquidar: 2 servicios 50% / 100%; 3 servicios 50% / 75% / 100%. No incluye: trámites y derechos gubernamentales, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('nogalar_2serv_2mas1_3cat_150_dic.html','w').write(H)
