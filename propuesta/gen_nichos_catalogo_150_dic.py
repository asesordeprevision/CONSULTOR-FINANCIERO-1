# Catálogo completo de nichos Mausoleo Nogalar (2 zonas, 2/4/8 urnas), formato 150 años, solo cifras confirmadas
src=open('gen_nichos_150_dic.py').read()
exec(src[:src.index('# ---------- A')])
head3=head+'''
table.nt{width:100%;border-collapse:separate;border-spacing:0;font-size:14.5px;background:#fff;border:3px solid #2e7d32;border-radius:14px;overflow:hidden}
.nt th{background:#2e7d32;color:#fff;font-size:13.5px;padding:6px 6px;text-align:center}
.nt td{padding:4px 7px;border-top:1px solid #dfe9df;text-align:center;line-height:1.15}
.nt td.n{text-align:left;font-weight:bold;color:#1f3d24}.nt td.n small{display:inline;margin-left:5px;font-weight:normal;color:#777;font-size:11.5px}
.nt td.c{font-weight:900;color:#1f5f2a;font-size:17px}.nt td s{color:#999}
.nt td.o{font-size:12px;color:#444;text-align:left}
.nt tr.sec td{background:#eef6ef;color:#1f5f2a;font-weight:bold;font-size:13.5px;text-align:left;padding:3px 10px}
.nt tr.pr td.n{color:#8a6420}.nt tr.sec.p td{background:#fbf3dc;color:#8a6420}
.nt .tg2{display:inline-block;background:#c62828;color:#fff;font-size:10.5px;border-radius:6px;padding:1px 5px;margin-left:4px;vertical-align:middle}
'''
def row(n,sub,lista,cont,lugar,m36,otras,cls='',tag=''):
    t=f'<span class="tg2">{tag}</span>' if tag else ''
    return f'<tr class="{cls}"><td class="n">{n}{t}<small>{sub}</small></td><td><s>{lista}</s></td><td class="c">{cont}</td><td>{lugar}</td><td><b>{m36}</b></td><td class="o">{otras}</td></tr>'
rows=''.join([
 '<tr class="sec"><td colspan="6">2 URNAS · Zona Mausoleo</td></tr>',
 row('Superior','827302','$32,000','$25,600','$12,800','$818.43','—','', 'MÁS ACCESIBLE'),
 row('Medio','827303 · a la vista','$43,205','$34,564','$17,282','$1,105.01','—'),
 row('Inferior','827304','$37,600','$30,080','$15,040','en folio','—'),
 '<tr class="sec p"><td colspan="6">⭐ 2 URNAS · Zona Premier (más privada, terraza y vista a Monterrey)</td></tr>',
 row('Superior','827314','$44,800','$35,840','$17,920','$1,145.80','Eng. 20% $7,616 + 35 × $868.22','pr'),
 row('Medio','827315 · a la vista','$60,485','$48,388','$24,194','en folio','—','pr','EXCLUSIVO'),
 '<tr class="sec"><td colspan="6">4 URNAS · Zona Mausoleo</td></tr>',
 row('Superior','827305','$64,000','$51,200','$12,800','$1,636.86','24 m: $8,160 + 23 × $2,007.36','','MEJOR POR LUGAR'),
 row('Medio','827306 · a la vista','$86,405','$69,124','$17,281','en folio','—'),
 row('Inferior','827307','$75,205','$60,164','$15,041','$1,923.44','48 m: $1,517.34 · eng. 20% $12,784.85 + 35 × $1,457.47'),
 '<tr class="sec"><td colspan="6">8 URNAS · Familiar cabecera · Zona Mausoleo</td></tr>',
 row('Medio','827309 · hasta 8 urnas Gayosso','$224,650','$179,720','$22,465','$5,745.65','48 m: $4,532.54 · 3 × $59,900.68'),
])
H=head3+'</style></head><body><div class="wrap" style="gap:9px">'+top+'''
<div class="hero"><div class="b" style="font-size:38px">Nichos · <span>Mausoleo Nogalar</span></div><div class="c">Piso 5 · a perpetuidad · precio congelado, sin intereses · 🎁 certificado vacacional con T. de crédito</div></div>
<div class="ph3" style="height:135px"><div><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">Nichos de madera y cristal</div></div><div><img src="fotos_nogalar/letrero_capillas_marianas_sn.jpg" style="object-position:28% 10%"><div class="lb">Capillas Marianas San Nicolás</div></div><div><img src="fotos_nogalar/olivo_sala.jpg"><div class="lb">Espacios de paz</div></div></div>
<table class="nt"><tr><th style="text-align:left">Nicho</th><th>Lista</th><th>Contado</th><th>Por lugar</th><th>T. crédito<br>36 meses</th><th>Otras formas</th></tr>'''+rows+'''</table>
<div class="hl"><div class="t">🎁 ¿Son 2 personas? 2 Esencial Pro + nicho 2 urnas de regalo</div><div class="s">Desde <b>$1,816.24 al mes</b> (T. crédito 48 m) o <b>$72,016</b> de contado: paga menos que los 2 servicios a lista ($96,600)</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso, Mausoleo Nogalar; vigencia al 31-dic-2026, sujeto a disponibilidad. "En folio": mensualidad que se confirma al generar su folio. Familiar: 8 urnas de medida Gayosso (mínimo 6 con urnas externas más grandes). Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: mantenimiento anual (2 urnas $1,150; 4 y 8 urnas $1,700) + conservación $900, apertura del nicho y grabado de placa. Uso: nicho 2 urnas 50% / 100%; 4 y 8 urnas 100% pagado.</div>
</div></body></html>'''
open('nichos_catalogo_150_nogalar_dic.html','w').write(H)
