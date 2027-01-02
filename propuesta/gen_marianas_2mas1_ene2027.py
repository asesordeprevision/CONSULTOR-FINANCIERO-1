# Propuesta ENERO 2027 Capillas Marianas (GCM8): Universal Pro 2+1 (826885) vs Premier Pro 2+1 (826890), encabezado "Enero 2027" sin fecha del día.
# Capturas del Cotizador, Fecha Precio 02/01/2027, Fin Vigencia 31/01/2027. WhatsApp 81 1627 6206.
import subprocess
subprocess.run(['python3','gen_propuesta_cierre_dic.py'],check=True)
s=open('propuesta_cierre_dic.html').read()
head=s[:s.index('</style>')]
head+='''
.cols{display:flex;gap:12px}
.cc{flex:1;border:3px solid #2e7d32;border-radius:14px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.cc.p{border-color:#c9a24a;box-shadow:0 0 0 3px #e6c66e}
.cc .h{background:#2e7d32;color:#fff;text-align:center;padding:6px 8px}
.cc.p .h{background:linear-gradient(135deg,#6b4c10,#c9a24a)}
.cc .h .t{font-size:23px;font-weight:900;letter-spacing:1px}.cc .h .s{font-size:13px;color:#e8f5e9}.cc.p .h .s{color:#fff4d6}
.cc .inc{background:#eef6ef;border:0;border-radius:0;padding:6px 12px}
.cc.p .inc{background:#fff8e1}
.cc .inc li{font-size:12.5px;line-height:1.28}
.cc .lp{text-align:center;font-size:13.5px;color:#888;padding:5px 8px 2px}.cc .lp s{color:#c62828;font-weight:bold}
.cc table{width:100%;border-collapse:collapse;font-size:13.5px}
.cc td{padding:3px 10px;border-top:1px solid #eee}
.cc td.m{font-weight:bold;color:#1f5f2a;text-align:right;white-space:nowrap;font-size:14.5px}
.cc tr.s td{background:#fff3c4}
.cc .pp{text-align:center;background:#1f5f2a;color:#fff;font-size:13px;padding:5px;margin-top:auto}
.cc.p .pp{background:#8a6420}
.ph3{height:215px}
.cc td{padding:4px 10px}
.mp{display:inline-block;background:#c62828;color:#fff;font-size:11px;font-weight:bold;padding:2px 7px;border-radius:8px;letter-spacing:1px}
'''
head+='</style>'
def col(cls,t,s,inc,lp,rows,pp):
    r=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td></tr>' for c,a,b in rows)
    li=''.join(f'<li>{x}</li>' for x in inc)
    return f'<div class="cc {cls}"><div class="h"><div class="t">{t}</div><div class="s">{s}</div></div><div class="inc"><ul>{li}</ul></div><div class="lp">{lp}</div><table>{r}</table><div class="pp">{pp}</div></div>'
U=col('','UNIVERSAL PRO · 2+1','3 servicios · sala Estándar 40 personas',
 ['Ataúd de metal o madera cat. Universal','Urna de madera cat. Universal','Sala de velación Estándar 24 h, 40 personas','Embalsamado, arreglo estético, cafetería y traslados locales','<b>Ambivalente:</b> inhumación o cremación al momento'],
 'Lista 3 servicios <s>$194,700.03</s> · 36 × <s>$5,412.66</s>',
 [('s','💳 T. crédito 48 m <span class="tg">DESDE</span>','48 × $2,618.98'),('','💳 T. crédito 36 m','36 × $3,319.93'),('','🏦 Débito 36 m','36 × $3,500.36'),('','📅 Enganche 20% + 35 m','$22,067.11 + 35 × $2,515.65'),('','💵 3 exhibiciones','3 × $34,611.60'),('s','💵 Contado <span class="tg">AHORRO 46.7%</span>','$103,845.19')],
 '2 Universal a lista cuestan $129,800: <b>el 3º sale de obsequio</b>')
P=col('p','PREMIER PRO · 2+1 ⭐','3 servicios · lujo completo · sala Premier 60 personas',
 ['<b>Ataúd de lujo</b> de metal o madera cat. Premier','<b>Urna de lujo</b> de madera cat. Premier y ataúd de lujo de presentación','<b>Sala Premier 24 h, 60 personas</b> · salas Premier y Magna (5º piso), Lourdes y Fátima (4º piso)','<span class="mp">MULTIPLAZA</span> válido en la red de 24 agencias Gayosso en México','1 copia del acta de defunción · <b>Ambivalente</b>'],
 'Lista 3 servicios <s>$257,250.00</s> · 36 × <s>$7,151.55</s>',
 [('s','💳 T. crédito 48 m <span class="tg">DESDE</span>','48 × $3,460.36'),('','💳 T. crédito 36 m','36 × $4,386.50'),('','🏦 Débito 36 m','36 × $4,624.90'),('','📅 Enganche 20% + 35 m','$29,156.46 + 35 × $3,323.84'),('','💵 3 exhibiciones','3 × $45,731.05'),('s','💵 Contado <span class="tg">AHORRO 46.7%</span>','$137,206.86')],
 '2 Premier a lista cuestan $171,500: <b>el 3º sale de obsequio</b>')
body=f'''</head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS · SAN PEDRO GARZA GARCÍA</div><div class="d">Previsión Familiar · Enero 2027</div></div></div>
<div class="rib">🎁 CONDICIONES DE ENERO 2027 · 3 SERVICIOS + 33.33% DE DESCUENTO 🎁<small>Folios limitados · su folio le respeta esta propuesta hasta el 31 de enero · sin pago ni compromiso</small></div>
<div class="hero"><div class="b" style="font-size:40px">Contrate 2 servicios y <span>el 3º es de obsequio</span></div><div class="c">Dos categorías, la misma oferta · el 3er servicio queda para quien usted designe, sin costo</div></div>
<div class="ph3"><div><img src="fotos_marianas/sala_premier_60_frontal.jpg"><div class="lb">Sala Premier · 60 personas</div></div><div><img src="fotos_marianas/lobby_salas_estar_recepcion.jpg"><div class="lb">Recepción y salas de estar</div></div><div><img src="fotos_marianas/capilla_ecumenica_nichos_premier.jpg"><div class="lb">Capilla ecuménica y nichos</div></div></div>
<div class="cols">{U}{P}</div>
<div class="hl"><div class="t">✈️ + Certificado Vacacional de obsequio con crédito a 36 o 48 meses, enganche o contado</div><div class="s">Folios limitados · aplican restricciones · 4 días / 3 noches todo incluido (tarifa regular $24,995; cuota de reservación desde $3,999)</div></div>
<div class="ben">
<div><b>🔒 Precio congelado</b>sin intereses y pagos anticipados sin penalización</div>
<div><b>📊 Úselo sin liquidar</b>50% el 1º, 75% el 2º, 100% el 3º; si falta, solo cubre la diferencia</div>
<div><b>🛡️ Protección del titular</b>si falta antes de terminar, se condona su servicio (25% pagado, 90 días)</div>
<div><b>📝 Anexo de beneficiarios</b>en cada contrato · 5 días hábiles para cancelar</div>
</div>
<div class="g150"><img src="logo_150_gayosso.jpg"><div><div class="t">150 años respaldando a las familias mexicanas</div><div class="s">Gayosso, contigo desde 1875 · más de 2 millones de mexicanos confían en nosotros · previsión, capillas, mausoleos y cementerios propios · ISO 9001</div></div></div>
<div class="cita"><div class="t">📅 Elija su categoría y separe hoy su folio con su correo</div><div class="s">Después le pido su INE para validar su folio · elija cómo contratar</div>
 <div class="stp"><div><b class="n">💻 En línea</b>Recibe el correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular</div><div><b class="n">🏛️ Presencial</b>Conozca Capillas Marianas con su folio, <b>con cita</b></div><div><b class="n">✅ Al firmar</b>Solo se carga el primer pago · <b>5 días hábiles</b> para cancelar</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso enero 2027, Funeraria Capillas Marianas (GCM8), Av. Lázaro Cárdenas 1005 Pte., Loma Larga, San Pedro Garza García, N.L.; claves Universal Pro 826885 ×3 y Premier Pro 826890 ×3; vigencia al 31-ene-2027, sujeto a confirmación en su folio. Totales: Universal 48 m $125,912.32 (ahorro 35.3%), contado $103,845.19 (46.7%); Premier 48 m $166,363.32 (35.3%), contado $137,206.86 (46.7%). Débito hasta 36 meses. Certificado con crédito a 36 o 48 meses, enganche o contado (no con débito), para el titular, sujeto a disponibilidad y a las condiciones de Royal Holiday. Multiplaza solo en Premier Pro. No incluye: derechos y trámites, flores, oficios religiosos, traslados foráneos. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('marianas_2mas1_universal_premier_ene2027.html','w').write(head+body)
