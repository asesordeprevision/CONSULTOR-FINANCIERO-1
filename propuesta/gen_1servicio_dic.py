src=open('propuesta_nogalar_7dic.html').read()
head=src.split('</style>')[0]+'''
.photos{height:150px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.cd{border:3px solid #2e7d32;border-radius:13px;overflow:hidden;background:#fff}
.cd.g{border-color:#c9a24a;box-shadow:0 0 0 2px #e6c66e}
.cd .h{background:#2e7d32;color:#fff;font-weight:bold;font-size:16.5px;padding:5px 10px;display:flex;justify-content:space-between;align-items:center}
.cd.g .h{background:#b8892f}
.cd .h small{font-size:12.5px;font-weight:normal;color:#e8f5e9}
.cd .bd{display:flex;padding:6px 10px;gap:8px;align-items:center}
.cd .l{flex:1.1;text-align:center;border-right:1px dashed #9cc59f;padding-right:6px}
.cd .l .ls{font-size:13px;color:#888}
.cd .l .v{font-size:31px;font-weight:900;color:#1f5f2a;line-height:1.05}.cd .l .v span{font-size:13px}
.cd .l .p{font-size:12.5px;color:#444}
.cd.full .r{flex:1.6}
.cd .r{flex:1;font-size:13px;line-height:1.4;color:#333}
.cd .r b{color:#1f5f2a}
.cd.full{grid-column:1/3}
.cd .tag{background:#c62828;color:#fff;font-size:11px;padding:2px 7px;border-radius:10px;margin-left:6px;letter-spacing:1px}
.cd .l .v{font-size:34px}.cd .h{font-size:16.5px}.cd.full .r{columns:2;column-gap:14px}.cd .inc{font-size:12.5px;color:#555;padding:0 10px 6px;font-style:italic}.up{display:flex;gap:8px;margin-top:9px}.up div{flex:1;background:#fff8e1;border:2px dashed #c9a24a;border-radius:11px;padding:6px 10px;font-size:13.5px;color:#5b4310;text-align:center}.up b{color:#1f5f2a}
</style></head>'''
def card(t,sub,lista,lm,v,plan,rows,cls='',tag='',inc=''):
    tg=f'<span class="tag">{tag}</span>' if tag else ''
    return f'''<div class="cd {cls}"><div class="h"><span>{t}{tg}</span><small>{sub}</small></div><div class="bd">
<div class="l"><div class="ls">Lista <s>{lista}</s> · <s>{lm}</s>/mes</div><div class="v">{v}<span>/mes</span></div><div class="p">{plan}</div></div>
<div class="r">{"<br>".join(rows)}</div></div><div class="inc">{inc}</div></div>'''
C=[
card('🕊️ ESENCIAL PRO · 1 servicio','827291','$48,300','$1,342.74','$1,111.79','36 meses T. crédito · < $38 diarios',
 ['💵 Contado <b>$32,844</b> · ahorra 32%','🏦 Débito 36 m <b>$1,172.21</b>','📉 12 meses: <b>$5,234.51</b>','+ 11 × <b>$2,697.52</b>'],cls='full',tag='ACCESIBLE',
 inc='Sala Estándar 20 personas · ataúd metálico · urna de madera · máximo 36 meses'),
card('🕊️ UNIVERSAL PRO · 1 servicio','827292','$62,300','$1,731.94','$1,434.05','36 meses T. crédito · < $48 diarios',
 ['💵 Contado <b>$39,872</b> · ahorra 36%','📆 3 pagos de <b>$13,289.34</b>','📉 12 meses: <b>$6,354.60</b>','+ 11 × <b>$3,274.74</b>'],cls='full',tag='EQUILIBRIO',
 inc='Sala Estándar 40 personas · ataúd de metal o madera · urna de madera'),
card('⭐ PREMIER PRO · 1 servicio','827294','$82,300','$2,287.94','$1,494.44','48 meses T. crédito · < $50 diarios',
 ['💵 Contado <b>$52,672</b> · ahorra 36%','💳 36 meses <b>$1,894.41</b>','🏦 Débito 36 m <b>$1,997.37</b>','📉 12 m: <b>$8,394.60</b> + 11 × <b>$4,326.02</b>'],cls='full g',tag='LA MÁS COMPLETA',
 inc='Sala Premier 60 personas · ataúd y urna de lujo · copia del acta · Multiplaza'),
]
body=f'''<body><div class="wrap">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">NUEVA CAPILLAS MARIANAS NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PRECIOS 2026 · PREVENTA DE DICIEMBRE ★<small>Un servicio funerario completo · elija su categoría · certificados vacacionales limitados</small></div>
<div class="hero"><div class="a">Proteja a su familia antes de que suban los precios</div><div class="b" style="font-size:46px;white-space:nowrap">1 servicio · <span>3 categorías</span></div><div class="c">Esencial, Universal o Premier: el mismo respaldo Gayosso, a su medida</div></div>
<div class="grid">{''.join(C)}</div>
<div class="up"><div>Esencial → Universal: <b>+$322/mes</b><br>sala para 40 y ataúd de madera</div><div>Universal 36 m → Premier 48 m: <b>+$60/mes</b><br>Sala Premier, lujo, acta y Multiplaza</div></div>
<div class="hl">
 <div>🔄 <b>AMBIVALENTE</b>al momento elige<br>inhumación o cremación</div>
 <div>🤝 <b>100% TRANSFERIBLE</b>usted decide quién lo usa<br>y lo cambia sin costo</div>
 <div class="mp">🔒 <b>PRECIO CONGELADO</b>sin intereses pagando a tiempo<br>· 5 días hábiles para cancelar</div>
</div>
<div class="gift"><div class="i">🏖️</div><div><div class="t">🎁 + Certificado vacacional Royal Holiday · 4 días / 3 noches</div><div class="s">Todo incluido · 2 adultos + 2 menores · tarifa regular $24,995 · reservación desde $3,999 · con tarjeta de crédito · <b style="color:#8a1c1c">LIMITADOS</b></div></div></div>
<div class="cita"><div class="t">📅 Aparte su folio hoy: se le respeta el precio 30 días</div><div class="s">Av. Nogalar Sur 420 A, San Nicolás, junto a AutoZone · acceso solo con folio y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Aparte su folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Visite Nogalar con su folio en el horario de su cita</div><div><b class="n">3</b>Firme desde su celular · se carga solo la 1ª mensualidad</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Precios del Cotizador Gayosso (Capillas Marianas Nogalar), preventa de diciembre sujeta a cambio y disponibilidad. Incluye por servicio: sala de velación 24 h (Esencial 20, Universal 40, Premier 60 personas), ataúd, urna, embalsamado, arreglo estético, cafetería y traslados locales. Multiplaza solo en Premier Pro (agencias de su categoría o inferior). Certificado con tarjeta de crédito, sujeto a términos de Royal Holiday. 12 meses con enganche de 15% domiciliado a tarjeta. No incluye trámites, derechos ni servicios religiosos.</div>
</div></body></html>'''
open('servicio1_3categorias_nogalar_dic.html','w').write(head+body)
