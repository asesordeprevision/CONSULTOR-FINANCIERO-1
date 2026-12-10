# Propuestas nicho grande 4 urnas Nogalar (superior 827305 / medio 827306): nichos solos y 2 Esencial + nicho, formato 150 años
src=open('gen_nichos_150_dic.py').read()
exec(src[:src.index('# ---------- A')])
head2=head+'''
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.kc .v{font-size:38px}.kc .ln{font-size:15px;color:#333;margin-top:3px;line-height:1.3}.kc .ln b{color:#1f5f2a}
.kc .pl{font-size:13px;color:#8a6420;font-weight:bold;margin-top:2px}
.cmp{background:#fff;border:2px dashed #2e7d32;border-radius:12px;padding:7px 14px;font-size:14px;line-height:1.4}
.cmp b.t{color:#1f5f2a;font-size:16px}
'''
def card(cls,tit,tag,lista,big,lbl,pl,lines,_x='',rg=''):
    t=f'<span class="tg">{tag}</span>' if tag else ''
    ln=''.join(f'<div class="ln">{x}</div>' for x in lines)
    r=f'<div class="rg">{rg}</div>' if rg else ''
    return f'''<div class="kc {cls}"><div class="h">{tit}{t}</div><div class="b">
<div class="l">Precio de lista <s>{lista}</s></div><div class="v">{big} <span>{lbl}</span></div><div class="pl">{pl}</div>{ln}{r}</div></div>'''
fotos='''<div class="ph3" style="height:{h}px"><div><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Nichos de madera y cristal</div></div><div><img src="fotos_nogalar/letrero_capillas_marianas_sn.jpg" style="object-position:28% 10%"><div class="lb">Capillas Marianas San Nicolás</div></div><div><img src="fotos_nogalar/{f3}"><div class="lb">{l3}</div></div></div>'''

# ---------- A: nicho grande 4 urnas solo ----------
cA=[card('','Nicho 4 urnas · superior','MEJOR PRECIO','$64,000 · 36 × $1,779.20','$51,200','de contado','$12,800 por lugar · ahorra $12,800',
  ['💳 T. crédito 36 m: <b>36 × $1,636.86</b>','📆 24 meses: enganche 15% <b>$8,160</b> + 23 × <b>$2,007.36</b>'],'',''),
 card('p best','⭐ Nicho 4 urnas · medio','A LA VISTA','$86,405 · 36 × $2,402.06*','$69,124','de contado','$17,281 por lugar · ahorra $17,281',
  ['💳 T. crédito 36 m: <b>36 × $2,209.89*</b>','👁️ Nivel a la altura de la vista, el más solicitado'],'','')]
A=head2+'</style></head><body><div class="wrap" style="gap:10px">'+top+'''
<div class="hero"><div class="a">Un solo lugar para reunir a su familia</div><div class="b" style="font-size:40px">Nicho grande · <span>4 urnas</span></div><div class="c">Mausoleo Nogalar, piso 5 · elija nivel superior o medio · a perpetuidad</div></div>
'''+fotos.format(h=295,f3='olivo_sala.jpg',l3='Espacios de paz')+'<div class="grid2">'+''.join(cA)+'''</div>
<div class="hl"><div class="t">4 lugares por el precio de 2 nichos chicos</div><div class="s">Nicho 4 urnas superior de contado $51,200 = 2 nichos de 2 urnas ($25,600 c/u), pero con su familia reunida en un mismo espacio</div></div>
<div class="ben"><div><b>Perpetuidad</b>Título de derecho de uso</div><div><b>4 ceremonias</b>de depósito de cenizas</div><div><b>Precio congelado</b>sin intereses pagando a tiempo</div><div><b>🎁 Certificado</b>vacacional con T. de crédito</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso, Mausoleo Nogalar: 827305 (superior) y 827306 (medio); vigencia al 31-dic-2026, sujeto a disponibilidad. *Mensualidades del nivel medio calculadas sobre el precio del Cotizador: se confirman en su folio. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: mantenimiento anual ($1,700 + conservación $900), apertura del nicho y grabado de placa. Uso: nicho 100% pagado.</div>
</div></body></html>'''
open('nicho4_sup_med_150_nogalar_dic.html','w').write(A)

# ---------- B: 2 Esencial + nicho 4 urnas ----------
cB=[card('','2 Esencial + 4 urnas · superior','MÁS ACCESIBLE','$160,600 · 36 × $4,464.68','$2,268.19','al mes · T. crédito 48 m','Menos de $76 diarios por todo',
  ['💵 Contado <b>$89,936</b> · ahorra $70,664 (44%)','💳 T. crédito 36 m: <b>36 × $2,875.25</b>'],'','🎁 De contado el nicho sale de regalo: paga $6,664 menos que los 2 servicios a lista'),
 card('p best','⭐ 2 Esencial + 4 urnas · medio','A LA VISTA','$183,005 · 36 × $5,087.54','$2,584.62','al mes · T. crédito 48 m','Menos de $87 diarios por todo',
  ['💵 Contado <b>$102,482.80</b> · ahorra $80,522 (44%)','💳 T. crédito 36 m: <b>36 × $3,276.38</b>'],'','💡 En paquete el nicho cuesta $48,387 de contado vs $69,124 solo')]
B=head2+'</style></head><body><div class="wrap" style="gap:10px">'+top+'''
<div class="hero"><div class="a">Protección completa: 2 servicios y un lugar para 4</div><div class="b" style="font-size:38px">2 Esencial Pro + <span>nicho 4 urnas</span></div><div class="c">Servicio funerario completo y lugar de descanso familiar en un solo plan</div></div>
'''+fotos.format(h=225,f3='sala_catafalco_frente.jpg',l3='Instalaciones Nogalar')+'<div class="grid2">'+''.join(cB)+'''</div>
<div class="cmp"><b class="t">¿Cuánto cuesta el nicho dentro del plan?</b> Sobre 2 Esencial solos ($1,559.20 a 48 m): nicho 4 urnas superior <b>+$709 al mes</b> · medio <b>+$1,025 al mes</b>. Medio vs superior: +$316 al mes o +$12,547 de contado.</div>
<div class="inc2"><div><b class="t">Cada servicio Esencial Pro incluye</b>Sala de velación 24 h (20 personas) · ataúd metálico cat. Esencial · embalsamado y arreglo estético · cafetería · traslados locales · <b>Ambivalente:</b> inhumación o cremación con urna de madera · 100% transferible</div>
<div><b class="t">Su nicho incluye</b>Construcción y 4 espacios en nicho, Mausoleo Nogalar piso 5 · 4 ceremonias de depósito de cenizas · derecho de uso a perpetuidad con título<br><b>🎁 Certificado vacacional</b> con tarjeta de crédito</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso, Nogalar: 827291 ×2 + 827305 / 827306; vigencia al 31-dic-2026, sujeto a disponibilidad. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: mantenimiento del nicho ($1,700 + conservación $900), apertura del nicho, grabado, trámites. Uso del paquete: 50% / 75% / 100% pagado.</div>
</div></body></html>'''
open('esencial2_nicho4_150_nogalar_dic.html','w').write(B)
