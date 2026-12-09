# Genera 2 propuestas para cliente que ya hizo recorrido en Nogalar: nichos solos (2 zonas x sup/medio) y 2 Esencial + nicho
s=open('nichos_mausoleo_premier_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.g150{display:flex;align-items:center;gap:14px;background:#14261a;border:3px solid #c9a24a;border-radius:14px;padding:8px 14px;color:#f3e3b3}
.g150 img{height:92px;border-radius:8px}
.g150 .t{font-size:19px;font-weight:bold;color:#e6c66e}.g150 .s{font-size:13.5px;line-height:1.35;margin-top:2px}
.ph3{display:flex;gap:8px;height:146px}.ph3 div{flex:1;border-radius:12px;overflow:hidden;position:relative}
.ph3 img{width:100%;height:100%;object-fit:cover}
.ph3 .lb{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:bold;padding:16px 8px 6px;text-align:center}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.kc{border:3px solid #2e7d32;border-radius:14px;overflow:hidden;background:#fff}
.kc.p{border-color:#c9a24a}.kc.best{box-shadow:0 0 0 4px #e6c66e}
.kc .h{display:flex;justify-content:space-between;align-items:center;background:#2e7d32;color:#fff;padding:5px 11px;font-size:15px;font-weight:bold}
.kc.p .h{background:linear-gradient(135deg,#8a6420,#c9a24a)}
.kc .h .tg{margin:0;background:#c62828}
.kc .b{padding:5px 11px 7px}
.kc .l{font-size:13px;color:#888}
.kc .v{font-size:31px;font-weight:900;color:#1f5f2a;line-height:1.1}.kc .v span{font-size:13.5px;font-weight:bold}
.kc .m{font-size:14.5px;color:#333;margin-top:1px}.kc .m b{color:#1f5f2a}
.kc .x{font-size:12px;color:#555;line-height:1.3;margin-top:2px}
.kc .rg{margin-top:4px;background:#fff3e0;border-radius:8px;padding:3px 8px;font-size:12.5px;font-weight:bold;color:#8a3b00}
.inc2{display:flex;gap:10px}.inc2>div{flex:1;background:#eef6ef;border-radius:12px;padding:7px 12px;font-size:13px;line-height:1.35}
.inc2 b.t{display:block;font-size:15px;color:#1f5f2a;margin-bottom:2px}
'''
top='''<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precio de preventa · su folio le respeta esta propuesta 30 días · lugares limitados</small></div>'''
g150='''<div class="g150"><img src="logo_150_gayosso.jpg"><div><div class="t">150 años respaldando a las familias mexicanas</div><div class="s">Gayosso, contigo desde 1875 · más de 2 millones de mexicanos confían en nosotros · la única funeraria con servicio integral: previsión, capillas, mausoleos y cementerios propios · ISO 9001</div></div></div>'''
cita='''<div class="cita"><div class="t">📅 Aparte hoy su folio de preventa</div><div class="s">Av. Nogalar Sur 420 A, San Nicolás · visitas solo con folio y en el horario de su cita</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta precio y beneficios <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · precio congelado · 5 días hábiles para cancelar</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>'''

# ---------- A: nichos solos ----------
b=s[s.index('<div class="zones">'):s.index('<div class="vig"')]
A=head+'</style></head><body><div class="wrap" style="gap:10px">'+top+'''
<div class="hero"><div class="a">Gracias por su visita a Capillas Marianas San Nicolás</div><div class="b" style="font-size:40px">Su nicho para 2 urnas · <span>elija zona y nivel</span></div><div class="c">Mausoleo Nogalar, piso 5 · un lugar propio, digno y a perpetuidad para su familia</div></div>
<div class="ph3"><div><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Nichos de madera y cristal</div></div><div><img src="fotos_nogalar/letrero_capillas_marianas_sn.jpg" style="object-position:28% 10%"><div class="lb">Capillas Marianas San Nicolás</div></div><div><img src="fotos_nogalar/olivo_sala.jpg"><div class="lb">Espacios de paz</div></div></div>
'''+b.replace('<div class="v">','<div class="v" style="font-size:30px">')+'''<div class="ben"><div><b>Perpetuidad</b>Título de derecho de uso</div><div><b>2 ceremonias</b>de depósito de cenizas</div><div><b>Precio congelado</b>sin intereses pagando a tiempo</div><div><b>🎁 Certificado</b>vacacional con T. de crédito</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso, Mausoleo Nogalar: 827302, 827303, 827314, 827315; vigencia al 31-dic-2026, sujeto a disponibilidad. *Mensualidades del nivel medio Premier calculadas sobre el precio del Cotizador: se confirman en su folio. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: mantenimiento anual ($1,150 + conservación $900), apertura del nicho y grabado de placa. Uso: nicho de 2 urnas 50% / 100% pagado.</div>
</div></body></html>'''
open('nichos_2zonas_150_nogalar_dic.html','w').write(A)

# ---------- B: 2 Esencial + nicho ----------
def card(cls,tit,tag,lista,v48,cont,v36,extra,rg):
    t=f'<span class="tg">{tag}</span>' if tag else ''
    return f'''<div class="kc {cls}"><div class="h">{tit}{t}</div><div class="b">
<div class="l">Lista <s>{lista}</s></div><div class="v">{v48} <span>al mes · T. crédito 48 m</span></div>
<div class="m">💵 Contado <b>{cont}</b> · 💳 36 m <b>{v36}</b></div><div class="x">{extra}</div><div class="rg">{rg}</div></div></div>'''
cards=[
 card('','Mausoleo · superior','MÁS ACCESIBLE','$128,600 · 36 × $3,575.08','$1,816.24','$72,016','$2,302.35','Enganche 15% $11,477.55 + 35 × $1,859.36 · débito 36 × $2,427.48','🎁 Nicho de regalo en todas las formas de pago'),
 card('','Mausoleo · medio','','$139,805 · 36 × $3,886.58','$1,974.49','$78,290.80','$2,502.96','A la altura de la vista · ahorro de contado $61,514 (44%)','🎁 Nicho de regalo en todas las formas de pago'),
 card('p best','⭐ Premier · superior','MEJOR VALOR','$141,400 · 36 × $3,930.92','$1,997.02','$79,184','$2,531.51','3 pagos de $26,392.03 · débito 35 m: $12,619.95 + 35 × $2,044.43','🎁 Nicho de regalo en todas las formas de pago'),
 card('p','⭐ Premier · medio','EXCLUSIVO','$157,084.99 · 36 × $4,366.96','$2,218.54','$87,967.59','$2,812.32','3 pagos de $29,319.60 · enganche 20% $18,693.11 + 35 × $2,131.02','🎁 Nicho de regalo de contado, 3 pagos y enganche'),
]
B=head+'</style></head><body><div class="wrap" style="gap:10px">'+top+'''
<div class="hero"><div class="a">Gracias por su visita · protección completa para 2 personas</div><div class="b" style="font-size:38px">2 Esencial Pro + <span>nicho 2 urnas</span></div><div class="c">Servicio funerario completo y lugar de descanso en un solo plan · paga menos que los 2 servicios a lista</div></div>
<div class="ph3" style="height:112px"><div><img src="fotos_nogalar/sala_catafalco_frente.jpg"><div class="lb">Sala de velación</div></div><div><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Mausoleo · nichos</div></div><div><img src="fotos_nogalar/letrero_capillas_marianas_sn.jpg" style="object-position:28% 10%"><div class="lb">Capillas Marianas San Nicolás</div></div></div>
<div class="grid">'''+''.join(cards)+'''</div>
<div class="hl"><div class="t">⭐ Zona Premier superior: solo $23 más al mes que Mausoleo medio</div><div class="s">Más privada, con terraza y vista a Monterrey · de contado, solo $893 más</div></div>
<div class="inc2"><div><b class="t">Cada servicio Esencial Pro incluye</b>Sala de velación 24 h (20 personas) · ataúd metálico cat. Esencial · embalsamado y arreglo estético · cafetería · traslados locales · <b>Ambivalente:</b> inhumación o cremación con urna de madera · 100% transferible</div>
<div><b class="t">Su nicho incluye</b>Construcción y 2 espacios en nicho, Mausoleo Nogalar piso 5 · 2 ceremonias de depósito de cenizas · derecho de uso a perpetuidad con título<br><b>🎁 Certificado vacacional</b> con tarjeta de crédito</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso 09/12/2026, Nogalar: 827291 ×2 + 827302 / 827303 / 827314 / 827315; vigencia al 31-dic-2026, sujeto a disponibilidad. Premier medio a 36 y 48 m supera los 2 servicios a lista: ahí el nicho zona Premier va por +$659/mes sobre 2 Esencial solos. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: mantenimiento del nicho ($1,150 + conservación $900), apertura del nicho, grabado, trámites. Uso del paquete: 50% / 75% / 100% pagado.</div>
</div></body></html>'''
open('esencial2_nicho_2zonas_150_nogalar_dic.html','w').write(B)
