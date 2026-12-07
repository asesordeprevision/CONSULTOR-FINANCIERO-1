import re
src=open('propuesta_nogalar_7dic.html').read()
head=src.split('<body>')[0]
N=[
dict(f='nicho2urnas_sup_nogalar_7dic',hero='Nicho para 2 urnas · <span>nivel superior</span>',c='Un lugar propio y digno para el descanso de su familia, a perpetuidad',
 lb='Su nicho · 2 urnas',
 pl=[('Nicho 2 urnas superior','$32,000')],n='36 mensualidades de $889.60',
 pmh='PRECIO DE PREVENTA · DESDE',pv='$818.43',px='36 meses con tarjeta de crédito · <b>sin enganche</b> · menos de $27 diarios<br><b style="color:#c62828">$71 menos cada mes que el precio de lista</b>',
 o=[('💵 Contado ★','$25,600','ahorra $6,400 (20%)'),('👥 Por lugar','$12,800','de contado, cada urna'),('💳 Crédito 36 m','$29,440','total · ahorra $2,560'),('🔒 Precio','congelado','sin intereses a tiempo')],
 hl=[('🕊️','A PERPETUIDAD','un lugar propio, para siempre,<br>sin pagarlo en el peor momento'),('⚱️','2 URNAS','ideal para pareja:<br>reunidos en un mismo lugar')],
 mp=('🎁','¿Y LOS SERVICIOS?','2 Esencial Pro + este nicho<br>de regalo desde $1,816.24/mes'),
 inc='⚱️ <b>Su nicho incluye:</b> construcción del nicho · 2 espacios para urnas · 2 ceremonias de depósito de cenizas<br>🏛️ Mausoleo de la nueva Capillas Marianas Nogalar · nichos de madera con frente de cristal',
 fine='Clave 827302 (nicho chico zona mausoleo, piso 5, nivel superior). Cuota anual: mantenimiento $1,150 + conservación $900, desde los 6 meses o el primer uso.'),
dict(f='nicho2urnas_med_nogalar_7dic',hero='Nicho para 2 urnas · <span>nivel medio</span>',c='A la altura de la vista: el nivel más solicitado del mausoleo, a perpetuidad',
 lb='Su nicho · 2 urnas',
 pl=[('Nicho 2 urnas medio','$43,205')],n='36 mensualidades de $1,201.10',
 pmh='PRECIO DE PREVENTA · DESDE',pv='$1,105.01',px='36 meses con tarjeta de crédito · <b>sin enganche</b> · menos de $37 diarios<br><b style="color:#c62828">A la altura de la vista por solo $287 más al mes que el superior</b>',
 o=[('💵 Contado ★','$34,564','ahorra $8,641 (20%)'),('👥 Por lugar','$17,282','de contado, cada urna'),('💳 Crédito 36 m','$39,748','total · ahorra $3,456'),('🔒 Precio','congelado','sin intereses a tiempo')],
 hl=[('🕊️','A PERPETUIDAD','un lugar propio, para siempre,<br>sin pagarlo en el peor momento'),('👁️','NIVEL MEDIO','a la altura de la vista:<br>el más cómodo para visitar')],
 mp=('🎁','¿Y LOS SERVICIOS?','2 Esencial Pro + este nicho<br>de regalo desde $1,974.49/mes'),
 inc='⚱️ <b>Su nicho incluye:</b> construcción del nicho · 2 espacios para urnas · 2 ceremonias de depósito de cenizas<br>🏛️ Mausoleo de la nueva Capillas Marianas Nogalar · nichos de madera con frente de cristal',
 fine='Clave 827303 (nicho chico zona mausoleo, piso 5, nivel medio). Cuota anual: mantenimiento $1,150 + conservación $900, desde los 6 meses o el primer uso.'),
dict(f='nicho4urnas_sup_nogalar_7dic',hero='Nicho para 4 urnas · <span>la familia reunida</span>',c='Nicho grande, nivel superior: el mejor precio por lugar, a perpetuidad',
 lb='Su nicho · 4 urnas',
 pl=[('Nicho 4 urnas superior','$64,000')],n='36 mensualidades de $1,779.20',
 pmh='PRECIO DE PREVENTA · DESDE',pv='$1,636.86',px='36 meses con tarjeta de crédito · <b>sin enganche</b> · menos de $55 diarios<br><b style="color:#c62828">Menos de $14 diarios por cada lugar</b>',
 o=[('💵 Contado ★','$51,200','ahorra $12,800 (20%)'),('👥 Por lugar','$12,800','de contado, cada urna'),('📉 Enganche 15%','$2,007.36','$8,160 + 23 meses'),('💳 Crédito 36 m','$58,880','total · ahorra $5,120')],
 hl=[('🕊️','A PERPETUIDAD','un lugar propio, para siempre,<br>sin pagarlo en el peor momento'),('⚱️','4 URNAS','padres e hijos reunidos<br>en un mismo lugar')],
 mp=('🎁','¿Y LOS SERVICIOS?','2 Esencial Pro + este nicho<br>desde $2,268.19/mes · contado $89,936'),
 inc='⚱️ <b>Su nicho incluye:</b> construcción del nicho grande · 4 espacios para urnas · 4 ceremonias de depósito de cenizas<br>🏛️ Mausoleo de la nueva Capillas Marianas Nogalar · nichos de madera con frente de cristal',
 fine='Clave 827305 (nicho grande zona mausoleo, piso 5, nivel superior). Cuota anual: mantenimiento $1,700 + conservación $900, desde los 6 meses o el primer uso.'),
dict(f='nicho4urnas_inf_nogalar_7dic',hero='Nicho para 4 urnas · <span>hasta 48 meses</span>',c='Nicho grande, nivel inferior: 4 lugares con la mensualidad más baja, a perpetuidad',
 lb='Su nicho · 4 urnas',
 pl=[('Nicho 4 urnas inferior','$75,205')],n='36 mensualidades de $2,090.70',
 pmh='PRECIO DE PREVENTA · DESDE',pv='$1,517.34',px='48 meses con tarjeta de crédito · <b>sin enganche</b> · menos de $51 diarios<br><b style="color:#c62828">Menos de $13 diarios por cada lugar</b>',
 o=[('💵 Contado ★','$60,164','ahorra $15,041 (20%)'),('📉 Enganche 20%','$1,457.47','$12,784.85 + 35 meses'),('💳 Crédito 36 m','$1,923.44','sin enganche'),('👥 Por lugar','$15,041','de contado, cada urna')],
 hl=[('🕊️','A PERPETUIDAD','un lugar propio, para siempre,<br>sin pagarlo en el peor momento'),('⚱️','4 URNAS','padres e hijos reunidos<br>en un mismo lugar')],
 mp=('💡','VS. NIVEL MEDIO','4 urnas, mismo mausoleo,<br>$8,960 menos de contado'),
 inc='⚱️ <b>Su nicho incluye:</b> construcción del nicho grande · 4 espacios para urnas · 4 ceremonias de depósito de cenizas<br>🏛️ Mausoleo de la nueva Capillas Marianas Nogalar · nichos de madera con frente de cristal',
 fine='Clave 827307 (nicho grande zona mausoleo, piso 5, nivel inferior). Cuota anual: mantenimiento $1,700 + conservación $900, desde los 6 meses o el primer uso.'),
dict(f='nicho_familiar_nogalar_7dic',hero='Nicho familiar · <span>hasta 8 urnas</span>',c='Nicho de cabecera, nivel medio: toda la familia en un solo lugar, a perpetuidad',
 lb='Su nicho familiar',
 pl=[('Nicho familiar medio','$224,650')],n='36 mensualidades de $6,245.27',
 pmh='PRECIO DE PREVENTA · DESDE',pv='$4,532.54',px='48 meses con tarjeta de crédito · <b>sin enganche</b> · menos de $152 diarios<br><b style="color:#c62828">Menos de $19 diarios por cada lugar</b>',
 o=[('💵 Contado ★','$179,720','ahorra $44,930 (20%)'),('📆 3 pagos','$59,900.68','al precio de contado'),('📉 12 meses','$14,760.63','enganche 15% $28,642.88'),('💳 Crédito 36 m','$5,745.65','sin enganche')],
 hl=[('🕊️','A PERPETUIDAD','un lugar propio, para siempre,<br>sin pagarlo en el peor momento'),('⚱️','8 URNAS','medida Gayosso · mínimo 6<br>con urnas externas más grandes')],
 mp=('👥','POR LUGAR','de contado $22,465<br>con 8 urnas'),
 inc='⚱️ <b>Su nicho incluye:</b> construcción del nicho familiar de cabecera · 8 espacios · 8 ceremonias de depósito de cenizas<br>🏛️ Mausoleo de la nueva Capillas Marianas Nogalar · nivel medio, a la altura de la vista',
 fine='Clave 827309 (nicho familiar cabecera zona mausoleo, piso 5, nivel medio). Capacidad: 8 urnas de medida Gayosso; con urnas externas más grandes, mínimo 6. Cuota anual: mantenimiento $1,700 + conservación $900, desde los 6 meses o el primer uso.'),
]
for d in N:
    rows=''.join(f'<div class="row"><span>{a}</span><s>{b}</s></div>' for a,b in d['pl'])
    opts=''.join(f'<div>{a}<b>{b}</b>{c}</div>' for a,b,c in d['o'])
    hl=''.join(f'<div>{e} <b>{t}</b>{s}</div>' for e,t,s in d['hl'])
    e,t,s=d['mp']; hl+=f'<div class="mp">{e} <b>{t}</b>{s}</div>'
    body=f'''<body><div class="wrap">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">NUEVA CAPILLAS MARIANAS NOGALAR</div><div class="d">Previsión Familiar · Lunes 7 de diciembre</div></div></div>
<div class="rib">★ A DÍAS DE ABRIR · PREVENTA DE DICIEMBRE ★<small>Precio de preventa de la nueva Capillas Marianas Nogalar · certificados vacacionales limitados</small></div>
<div class="hero"><div class="a">Gracias por escribir: abrimos en diciembre en San Nicolás</div><div class="b" style="font-size:44px;white-space:nowrap">{d['hero']}</div><div class="c">{d['c']}</div></div>
<div class="photos">
 <div class="p"><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">{d['lb']}</div></div>
 <div class="p"><img src="fotos_nogalar/fachada_noche_sin_texto.jpg"><div class="lb">Nueva Capillas Marianas Nogalar</div></div>
 <div class="p"><img src="fotos_nogalar/olivo_sala.jpg"><div class="lb">Espacios de paz y recogimiento</div></div>
</div>
<div class="price">
 <div class="pl"><div style="text-align:center;font-size:15px;color:#666;margin-bottom:2px">Precio de lista</div>
  {rows}
  <div class="tot"><span>Total</span><s>{d['pl'][0][1]}</s></div>
  <div class="n">{d['n']}</div></div>
 <div class="pm"><div class="h">{d['pmh']}</div><div class="v">{d['pv']}<span>/mes</span></div>
  <div class="x">{d['px']}</div></div>
</div>
<div class="opts">{opts}</div>
<div class="hl">{hl}</div>
<div class="inc1">{d['inc']}</div>
<div class="gift"><div class="i">🏖️</div><div><div class="t">🎁 + Certificado vacacional Royal Holiday · 4 días / 3 noches</div><div class="s">Todo incluido · 2 adultos + 2 menores · tarifa regular $24,995 · reservación desde $3,999 · con tarjeta de crédito · <b style="color:#8a1c1c">LIMITADOS</b></div></div></div>
<div class="cita"><div class="t">📅 Le agendo su visita: aparte su folio y se le respeta 30 días</div><div class="s">Av. Nogalar Sur 420 A, San Nicolás, junto a AutoZone · acceso solo con folio y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Aparte su folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Visite el mausoleo con su folio en el horario de su cita</div><div><b class="n">3</b>Firme desde su celular · se carga solo la 1ª mensualidad</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Precios del Cotizador Gayosso, preventa de diciembre sujeta a cambio y disponibilidad. {d['fine']} No incluye apertura del nicho, placa, derechos ni trámites. Certificado con tarjeta de crédito, sujeto a términos de Royal Holiday. Ceder el contrato cuesta 10%.</div>
</div></body></html>'''
    open(d['f']+'.html','w').write(head+body)
    print(d['f'])
