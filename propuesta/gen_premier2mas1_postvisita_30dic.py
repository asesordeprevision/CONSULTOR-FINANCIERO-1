# Premier Pro 2+1 Nogalar (827294 x3) POST-VISITA (matrimonio + hija), 30-dic. Base CSS: esencial2_nicho_2zonas_150_nogalar_dic.html
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
g150=s[s.index('<div class="g150">'):s.index('<div class="cita">')]
head=s[:s.index('</style>')]+'''
.prod{display:flex;gap:7px;border:3px solid #c9a24a;border-radius:14px;padding:7px}
.prod .c{flex:1;text-align:center;font-size:11.5px;line-height:1.2;color:#333}
.prod .c .im{height:78px;border-radius:8px;overflow:hidden;background:#f3efe6}
.prod .c img{width:100%;height:100%;object-fit:contain}
.prod .c b{display:block;color:#1f5f2a;font-size:12.5px;margin-top:2px}
table.t{width:100%;border-collapse:collapse;font-size:13.5px}
table.t th{background:#1f5f2a;color:#fff;padding:5px 6px;font-size:12.5px}
table.t td{padding:5px 6px;border-bottom:1px solid #e2e2e2;text-align:center}
table.t td:first-child{text-align:left;font-weight:bold;color:#1f5f2a}
table.t tr.g td{background:#fff8e1}
table.t tr.l td{color:#888}
table.t b{font-size:15px;color:#111}
.ct{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.ct div{background:#eef6ef;border-radius:10px;padding:5px 9px;font-size:12.5px;line-height:1.28}
.ct b{color:#1f5f2a}
.sh{font-weight:bold;color:#6b4c10;font-size:15px;letter-spacing:.5px;margin:-2px 0 -4px}
'''
rows=[('l','Precio de lista','36 × $6,863.82','<s>$246,900</s>','—','—','—'),
('g','⭐ Contado','1 pago','<b>$131,686.58</b>','<b>$115,213 (47%)</b>','Los 3 desde el día 15','Desde la firma'),
('','3 exhibiciones','3 × $43,891.14','$131,686.58','$115,213 (47%)','1º con la 2ª exhibición','Desde la 1ª'),
('g','Enganche 20%','$27,983.40 + 35 × $3,190.11','$139,917','$106,983 (43%)','Pago 14 · 25 · 35','Pago 3'),
('','Enganche 15%','$20,987.55 + 35 × $3,399.98','$139,917','$106,983 (43%)','Pago 15 · 25 · 35','Pago 5'),
('','T. crédito 36 m','36 × $4,210.02','$151,440','$95,460 (39%)','Pago 18 · 27 · 36','Pago 9'),
('','T. crédito 48 m','48 × $3,321.14','$159,670','$87,230 (35%)','Pago 25 · 37 · 48','Pago 13')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td>{b}</td><td>{p}</td><td>{h}</td><td>{u}</td><td>{q}</td></tr>' for c,a,b,p,h,u,q in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Propuesta personalizada · Miércoles 30 de diciembre</div></div></div>
<div class="rib">⏳ PRECIO DE PREVENTA 2026 · ÚLTIMO DÍA: MAÑANA JUEVES 31 ⏳<small>Gayosso confirmó: el 1 de enero de 2027 entra en vigor un incremento de precios</small></div>
<div class="hero"><div class="a">Gracias por su visita · para usted, su pareja y su hija</div><div class="b" style="font-size:42px">Premier Pro 2 + 1 · <span>¡el 3º de regalo!</span></div><div class="c">2 servicios a lista cuestan <s>$164,600</s>: de contado usted protege a los 3 por <b>$131,687</b></div></div>
<div class="prod">
<div class="c"><div class="im"><img src="ataudes/celesti.jpg"></div><b>Ataúd de lujo</b>metal o madera</div>
<div class="c"><div class="im"><img src="ataudes/aztran_cr.jpg"></div><b>Presentación de lujo</b>si eligen cremación</div>
<div class="c"><div class="im"><img src="ataudes/pacis.jpg"></div><b>Urna Premier</b>de madera</div>
<div class="c" style="flex:1.7;text-align:left;font-size:12.5px;line-height:1.35;padding-top:4px">🏛️ <b style="display:inline">Sala Premier 24 h · 60 personas</b>, ecuménica<br>⚱️ <b style="display:inline">Ambivalente:</b> inhumación o cremación, se decide ese día<br>💐 Embalsamado, arreglo, cafetería y traslados locales<br>📄 1 copia de acta · 📍 Multiplaza: red de 24 agencias Gayosso</div>
</div>
<div class="sh">CADA FORMA DE PAGO, DESDE PRECIO DE LISTA</div>
<table class="t"><tr><th>Forma</th><th>Pagos</th><th>Precio</th><th>Ahorro</th><th>Uso 1º · 2º · 3º</th><th>Protección titular*</th></tr>'''+tr+'''</table>
<div class="sh">LO QUE LE GARANTIZA SU CONTRATO (PROFECO 3692-2022)</div>
<div class="ct">
<div>🔒 <b>Precio congelado</b> y <b>sin intereses</b> pagando a tiempo; adelantar pagos sin penalización</div>
<div>🛡️ <b>Si el titular faltara</b>, Gayosso condona su servicio con 25% pagado, 90 días y 18–60 años al firmar*</div>
<div>📅 <b>Listo desde el día 15.</b> Antes del %, solo se cubre la diferencia, no todo el saldo</div>
<div>🔁 <b>100% transferible:</b> usuarios sin costo · <b>Anexo de beneficiarios</b> en su contrato</div>
<div>🏛️ Si Nogalar aún no abre, el servicio se da en <b>Capillas Marianas</b> con las mismas condiciones</div>
<div>✍️ <b>5 días hábiles</b> para cancelar con devolución íntegra</div>
</div>
<div class="hl"><div class="t" style="font-size:16px">✈️ Con tarjeta de crédito: Certificado Vacacional Royal Holiday · certificados limitados</div><div class="s" style="font-size:12.5px">4 días / 3 noches todo incluido · tarifa regular $24,995 · cuota de reservación desde $3,999</div></div>
'''+g150+'''<div class="cita"><div class="t">✅ Apártelo hoy: su folio le respeta este precio hasta el 31</div>
 <div class="stp"><div><b class="n">1</b>Su <b>correo</b> y su <b>INE</b> · sin pago ni compromiso</div><div><b class="n">2</b>Correo <b>"Asegura hoy la paz del mañana"</b> de ABRAHAM CUTIPA QUENAYA</div><div><b class="n">3</b>Firma <b>en línea</b> desde su celular o <b>en persona</b></div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), clave 827294 ×3; T. crédito 36/48 por confirmar en su folio. *Protección del titular: al corriente, ≥25% pagado, ≥90 días de la firma, 18–60 años al firmar; una vez por titular. Uso triplex 50% / 75% / 100%. NO incluye: derechos y trámites gubernamentales, flores, sacerdote, capilla y oficios (se contratan al momento si la familia lo desea), traslados foráneos, embalsamamiento clínico. Certificado: titular, sujeto a disponibilidad y condiciones de Royal Holiday.</div>
</div></body></html>'''
open('premier2mas1_postvisita_30dic.html','w').write(H)
