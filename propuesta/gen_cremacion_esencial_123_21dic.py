# Cremación + velación (ceremonia en la sala contratada): Esencial Pro 1, 2 y 3 servicios, Nogalar, formato "150 años". Base: head de gen_3serv_3cat_150_dic
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.cats{display:flex;gap:8px}
.cat{flex:1;border-radius:12px;background:#eef6ef;padding:7px 10px;font-size:12px;line-height:1.28;border:2px solid #cfe3d2}
.cat.p{background:#fff8e1;border-color:#c9a24a}
.cat .n{font-size:17px;font-weight:bold;color:#1f5f2a;margin-bottom:2px}
.cat.p .n{color:#8a6420}
.ph3{display:flex;gap:6px;width:330px}
.ph3 img{flex:1;width:0;height:118px;object-fit:cover;border-radius:10px}
.ph3 .ur{object-fit:contain;background:#fff}
.tbl table{font-size:14px}
.tbl td,.tbl th{padding:3px 8px;text-align:center}
.tbl td:first-child,.tbl th:first-child{text-align:left}
.tbl td.m{font-size:15.5px}
.tbl td.na{color:#999;font-weight:normal;font-size:12px}
.hl .s{font-size:12.5px}
.tbl td,.tbl th{padding:2px 8px}
.g150{padding:5px 12px}
'''
def c(x):
    return f'<td class="m">{x}</td>' if not x.startswith('—') else f'<td class="na">{x}</td>'
rows=[('l','Precio de lista','$48,300','$96,600','$144,900'),
 ('l','Mensualidad de lista (36 m)','36 × $1,342.74','36 × $2,685.48','36 × $4,028.22'),
 ('s','💳 T. crédito 48 meses','— máximo 36 m','48 × $1,559.20','48 × $2,338.80'),
 ('s','💳 T. crédito 36 meses','36 × $1,111.79','36 × $1,976.51','36 × $2,964.77'),
 ('','🏦 Débito','36 × $1,172.21','$9,853.20 + 35 × $1,596.22','—'),
 ('','📅 35 meses · enganche 20%','—','$13,137.60 + 35 × $1,497.69','$19,706.40 + 35 × $2,246.53'),
 ('','📅 12 meses · enganche 15%','$5,234.51 + 11 × $2,697.52','$9,853.20 + 11 × $5,077.68','$14,779.80 + 11 × $7,616.52'),
 ('','💵 3 exhibiciones','—','3 × $20,605.94','3 × $30,908.91'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$32,844','$61,824','$92,736'),
 ('a','Ahorro de contado vs lista','$15,456 (32%)','$34,776 (36%)','$52,164 (36%)'),
 ('a','De contado, por persona','$32,844','$30,912','$30,912')]
tr=''
for cl,a,*v in rows:
    if cl=='a': tr+=f'<tr class="s"><td><b>{a}</b></td>'+''.join(f'<td class="a">{x}</td>' for x in v)+'</tr>'
    else: tr+=f'<tr class="{cl}"><td>{a}</td>'+''.join(c(x) for x in v)+'</tr>'
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Lunes 21 de diciembre</div></div></div>
<div class="rib">★ PREVENTA · PRECIOS 2026 HASTA EL 31 DE DICIEMBRE ★<small>Folios limitados · su folio le respeta esta propuesta 30 días · cita presencial sin compromiso</small></div>
<div class="hero"><div class="a">Plan de cremación con velación y despedida</div><div class="b" style="font-size:38px">Esencial Pro · <span>1, 2 o 3 servicios</span></div><div class="c">La despedida se realiza en su sala de velación, un espacio ecuménico que respeta toda creencia</div></div>
<div class="cats">
<div class="ph3"><img src="fotos_nogalar/sala_catafalco_plantas.jpg"><img class="ur" src="ataudes/oblatio.jpg"></div>
<div class="cat"><div class="n">🕊️ Cada servicio incluye</div>Sala de velación 24 h para <b>20 personas</b> · <b>cremación</b> con <b>urna de madera</b> cat. Esencial · ataúd de presentación para la velación · embalsamado y arreglo estético · cafetería básica · traslados locales · asesoría en trámites · <b>Ambivalente:</b> si la familia lo decide, también inhumación</div>
<div class="cat p"><div class="n">⛪ ¿Y la capilla?</div>Gayosso es <b>ecuménico</b>: la ceremonia se hace en su sala, sin imágenes religiosas. La capilla y el oficio religioso <b>no se incluyen a propósito</b>: si su familia los desea, se contratan al momento. <b>No paga hoy por algo que quizá no use.</b></div>
</div>
<div class="tbl"><div class="h">FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>1 servicio</th><th>2 servicios</th><th>3 servicios</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🕯️ ¿Dónde quedarán las cenizas? 2 servicios + nicho de regalo: desde 48 × $1,816.24</div><div class="s">Nicho para 2 urnas a perpetuidad en el Mausoleo Nogalar ($72,016 de contado: solo $10,192 más que los 2 servicios) · ✈️ Con tarjeta de crédito: Certificado Vacacional Royal Holiday de obsequio · <b>certificados limitados</b> (cuota de reservación desde $3,999) · 📝 Anexo de beneficiarios en cada contrato</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Separe su cita con su correo electrónico</div><div class="s">Conozca su sala y el mausoleo · L–V 9:00–16:00 · sáb 9:00–13:00 · precio 2026 hasta el 31</div>
 <div class="stp"><div><b class="n">1</b>Su <b>correo</b>: le separo día y hora</div><div><b class="n">2</b>Su <b>INE</b>: valida su folio y le recibimos en las instalaciones</div><div><b class="n">3</b><b>Sin pago ni compromiso</b> · precio respetado 30 días</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), clave 827291 ×1/×2/×3; precios sujetos a confirmación en su folio. 1 servicio: plazo máximo 36 meses; 48 meses en contratos mayores a $70,000. Uso antes de liquidar: 1 servicio 100%; 2 servicios 50% / 100%; 3 servicios 50% / 75% / 100%. No incluye: capilla y oficios religiosos, flores, trámites y derechos gubernamentales, traslados foráneos, mantenimiento de nicho. Certificado vacacional: titular del contrato, sujeto a disponibilidad y a las condiciones de Royal Holiday.</div>
</div></body></html>'''
open('cremacion_esencial_123_21dic.html','w').write(H)
