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
.photos{height:190px}.cd .h{font-size:15.5px}
</style></head>'''
def card(t,sub,lista,lm,v,plan,rows,cls='',tag=''):
    tg=f'<span class="tag">{tag}</span>' if tag else ''
    return f'''<div class="cd {cls}"><div class="h"><span>{t}{tg}</span><small>{sub}</small></div><div class="bd">
<div class="l"><div class="ls">Lista <s>{lista}</s> · <s>{lm}</s>/mes</div><div class="v">{v}<span>/mes</span></div><div class="p">{plan}</div></div>
<div class="r">{"<br>".join(rows)}</div></div></div>'''
C=[
card('🕊️ ESENCIAL PRO · 1 servicio','827291','$48,300','$1,342.74','$1,111.79','36 meses T. crédito · sin enganche',
 ['💵 Contado <b>$32,844</b> · ahorra 32%','🏦 Débito 36 m <b>$1,172.21</b>','📉 12 m: <b>$5,234.51</b>','+ 11 × <b>$2,697.52</b>'],tag='1 PERSONA'),
card('🕊️ ESENCIAL PRO · 2 servicios','827291 ×2','$96,600','$2,685.48','$1,559.20','48 m T. crédito · < $26/día c/u',
 ['💵 Contado <b>$61,824</b>','📆 3 pagos de <b>$20,605.94</b>','💳 36 meses <b>$1,976.51</b>','🏦 Débito 35 m <b>$1,596.22</b>*'],tag='2 PERSONAS'),
card('🎁 UNIVERSAL PRO · 2 + 1','827292 ×3','$186,900','$5,195.82','$2,514.06','48 m T. crédito · < $28/día c/u',
 ['💵 Contado <b>$99,685</b>','📆 3 pagos de <b>$33,225.01</b>','💳 36 meses <b>$3,186.93</b>','2 a lista <s>$124,600</s>: ¡el 3º gratis!'],cls='g',tag='POPULAR'),
card('⭐ PREMIER PRO · 2 + 1','827294 ×3','$246,900','$6,863.82','$3,321.14','48 m T. crédito · < $37/día c/u',
 ['💵 Contado <b>$131,687</b>','💳 36 meses <b>$4,210.02</b>','🏛️ Sala Premier 60 personas','2 a lista <s>$164,600</s>: ¡el 3º gratis!'],tag='COMPLETA'),
]
body=f'''<body><div class="wrap">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">NUEVA CAPILLAS MARIANAS NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PRECIOS 2026 · PREVENTA DE DICIEMBRE ★<small>Contrate 2 servicios y el 3º es de regalo · certificados vacacionales limitados</small></div>
<div class="hero"><div class="a">Proteja a su familia antes de que suban los precios</div><div class="b" style="font-size:46px;white-space:nowrap">Esencial Pro o <span>2 + 1 de regalo</span></div><div class="c">Elija según cuántas personas quiere proteger: 1, 2 o 3 servicios completos</div></div>
<div class="photos">
 <div class="p"><img src="fotos_nogalar/letrero_capillas_marianas_sn.jpg" style="object-position:50% 12%"><div class="lb">Capillas Marianas San Nicolás</div></div>
 <div class="p"><img src="fotos_nogalar/sala_catafalco_frente.jpg"><div class="lb">Sala de velación</div></div>
 <div class="p"><img src="fotos_nogalar/fachada_plaza_gayosso2.jpg" style="object-position:50% 70%"><div class="lb">Acceso y estacionamiento</div></div>
</div>
<div class="grid">{''.join(C)}</div>
<div class="hl">
 <div>🔄 <b>AMBIVALENTE</b>al momento elige<br>inhumación o cremación</div>
 <div>🤝 <b>100% TRANSFERIBLE</b>el 3º servicio puede ser<br>para otro familiar, sin costo</div>
 <div class="mp">🔒 <b>PRECIO CONGELADO</b>sin intereses pagando a tiempo<br>· 5 días hábiles para cancelar</div>
</div>
<div class="gift"><div class="i">🏖️</div><div><div class="t">🎁 + Certificado vacacional Royal Holiday · 4 días / 3 noches</div><div class="s">Todo incluido · 2 adultos + 2 menores · tarifa regular $24,995 · reservación desde $3,999 · con tarjeta de crédito · <b style="color:#8a1c1c">LIMITADOS</b></div></div></div>
<div class="cita"><div class="t">📅 Aparte su folio hoy: se le respeta el precio 30 días</div><div class="s">Av. Nogalar Sur 420 A, San Nicolás, junto a AutoZone · acceso solo con folio y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Aparte su folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Visite Nogalar con su folio en el horario de su cita</div><div><b class="n">3</b>Firme desde su celular · se carga solo la 1ª mensualidad</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Precios del Cotizador Gayosso (Capillas Marianas Nogalar), preventa de diciembre sujeta a cambio y disponibilidad. Incluye por servicio: sala de velación 24 h (Esencial 20, Universal 40, Premier 60 personas), ataúd, urna, embalsamado, arreglo estético, cafetería y traslados locales. Multiplaza solo en Premier Pro (agencias de su categoría o inferior). Certificado con tarjeta de crédito, sujeto a términos de Royal Holiday. *Débito 35 m con enganche de $9,853.20. No incluye trámites, derechos ni servicios religiosos.</div>
</div></body></html>'''
open('servicios_2mas1_esencial_nogalar_dic.html','w').write(head+body)
