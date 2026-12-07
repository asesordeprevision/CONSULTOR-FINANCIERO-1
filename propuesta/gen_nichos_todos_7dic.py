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
</style></head>'''
def card(t,sub,lista,lm,v,plan,rows,cls='',tag=''):
    tg=f'<span class="tag">{tag}</span>' if tag else ''
    return f'''<div class="cd {cls}"><div class="h"><span>{t}{tg}</span><small>{sub}</small></div><div class="bd">
<div class="l"><div class="ls">Lista <s>{lista}</s> · <s>{lm}</s>/mes</div><div class="v">{v}<span>/mes</span></div><div class="p">{plan}</div></div>
<div class="r">{"<br>".join(rows)}</div></div></div>'''
C=[
card('⚱️ 2 URNAS · Superior','clave 827302','$32,000','$889.60','$818.43','36 meses T. crédito · sin enganche',
 ['💵 Contado <b>$25,600</b>','ahorra $6,400 (20%)','👥 <b>$12,800</b> por lugar'],tag='MÁS ACCESIBLE'),
card('⚱️ 2 URNAS · Medio','clave 827303','$43,205','$1,201.10','$1,105.01','36 meses T. crédito · sin enganche',
 ['💵 Contado <b>$34,564</b>','ahorra $8,641 (20%)','👁️ a la altura de la vista','solo <b>+$287/mes</b> vs superior'],cls='g',tag='MÁS SOLICITADO'),
card('⚱️ 4 URNAS · Superior','clave 827305','$64,000','$1,779.20','$1,636.86','36 meses T. crédito · sin enganche',
 ['💵 Contado <b>$51,200</b>','👥 <b>$12,800</b> por lugar','📉 Enganche 15% <b>$8,160</b>','+ 23 meses de <b>$2,007.36</b>'],tag='MEJOR POR LUGAR'),
card('⚱️ 4 URNAS · Inferior','clave 827307','$75,205','$2,090.70','$1,517.34','48 meses T. crédito · sin enganche',
 ['💳 36 meses <b>$1,923.44</b>','💵 Contado <b>$60,164</b>','📉 Enganche 20% <b>$12,784.85</b>','+ 35 meses de <b>$1,457.47</b>']),
card('👨‍👩‍👧‍👦 NICHO FAMILIAR · Cabecera, nivel medio','clave 827309 · 8 urnas Gayosso (mínimo 6 con urnas externas)','$224,650','$6,245.27','$4,532.54','48 meses T. crédito · sin enganche · < $19 diarios por lugar',
 ['💵 Contado <b>$179,720</b> · ahorra $44,930 · <b>$22,465 por lugar</b>','📆 3 pagos de <b>$59,900.68</b> al precio de contado','💳 36 meses <b>$5,745.65</b> · 📉 12 m: <b>$28,642.88</b> + 11 × <b>$14,760.63</b>'],cls='full'),
]
body=f'''<body><div class="wrap">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">NUEVA CAPILLAS MARIANAS NOGALAR</div><div class="d">Previsión Familiar · Lunes 7 de diciembre</div></div></div>
<div class="rib">★ A DÍAS DE ABRIR · PREVENTA DE DICIEMBRE ★<small>Precio de preventa de la nueva Capillas Marianas Nogalar · certificados vacacionales limitados</small></div>
<div class="hero"><div class="a">Gracias por escribir: abrimos en diciembre en San Nicolás</div><div class="b" style="font-size:46px;white-space:nowrap">Elija su nicho · <span>a perpetuidad</span></div><div class="c">2, 4 u 8 urnas en el mausoleo de Nogalar: un lugar propio para reunir a su familia</div></div>
<div class="photos">
 <div class="p"><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Mausoleo · nichos de madera y cristal</div></div>
 <div class="p"><img src="fotos_nogalar/letrero_capillas_marianas_sn.jpg" style="object-position:50% 12%"><div class="lb">Capillas Marianas San Nicolás</div></div>
 <div class="p"><img src="fotos_nogalar/fachada_plaza_gayosso2.jpg" style="object-position:50% 70%"><div class="lb">Acceso y estacionamiento</div></div>
</div>
<div class="grid">{''.join(C)}</div>
<div class="hl">
 <div>🕊️ <b>A PERPETUIDAD</b>construcción, espacios y ceremonias<br>de depósito de cenizas incluidas</div>
 <div>🔒 <b>PRECIO CONGELADO</b>sin intereses pagando a tiempo<br>y pagos anticipados sin penalización</div>
 <div class="mp">🎁 <b>¿Y LOS SERVICIOS?</b>2 Esencial Pro + nicho 2 urnas<br>de regalo desde $1,816.24/mes</div>
</div>
<div class="gift"><div class="i">🏖️</div><div><div class="t">🎁 + Certificado vacacional Royal Holiday · 4 días / 3 noches</div><div class="s">Todo incluido · 2 adultos + 2 menores · tarifa regular $24,995 · reservación desde $3,999 · con tarjeta de crédito · <b style="color:#8a1c1c">LIMITADOS</b></div></div></div>
<div class="cita"><div class="t">📅 Le agendo su visita: aparte su folio y se le respeta 30 días</div><div class="s">Av. Nogalar Sur 420 A, San Nicolás, junto a AutoZone · acceso solo con folio y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Aparte su folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Visite el mausoleo con su folio en el horario de su cita</div><div><b class="n">3</b>Firme desde su celular · se carga solo la 1ª mensualidad</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Precios del Cotizador Gayosso (Mausoleo Nogalar, piso 5), preventa de diciembre sujeta a cambio y disponibilidad. Cuota anual desde los 6 meses o el primer uso: 2 urnas $1,150 + $900; 4 y 8 urnas $1,700 + $900. No incluye apertura del nicho, placa, derechos ni trámites. Certificado con tarjeta de crédito, sujeto a términos de Royal Holiday. Ceder el contrato cuesta 10%.</div>
</div></body></html>'''
open('nichos_todos_nogalar_7dic.html','w').write(head+body)
