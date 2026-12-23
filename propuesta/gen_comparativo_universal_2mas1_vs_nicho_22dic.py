# 22-dic: comparativo Universal 2+1 (827292x3) vs 2 Universal + nicho chico 2 urnas inferior (827292x2 + 827304), Nogalar, formato "150 años". Cifras confirmadas (2+1 FCN1 29-nov/15-dic; nicho 22-dic).
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.wrap>*{flex-shrink:0}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.cmp .o{border-radius:12px;overflow:hidden;border:2px solid #1f5f2a;background:#fff}
.cmp .o.n{border-color:#b8913a}
.cmp .o .ph{height:215px;position:relative}.cmp .o .ph img{width:100%;height:100%;object-fit:cover}
.cmp .o .ph .lb{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(transparent,rgba(0,0,0,.8));color:#fff;font-weight:bold;font-size:20px;padding:20px 10px 6px;text-align:center}
.cmp .o .bd{padding:7px 10px;font-size:14.5px;line-height:1.3}
.cmp .o .bd b.t{display:block;font-size:15px;color:#1f5f2a}
.ctb table{width:100%;border-collapse:collapse;font-size:15px}
.ctb th{background:#1f5f2a;color:#fff;padding:5px 8px;font-size:14px}
.ctb th.n{background:#8a6a24}
.ctb td{padding:5px 8px;border-bottom:1px solid #e3dccb;text-align:center}
.ctb td:first-child{text-align:left;font-weight:bold;color:#333}
.ctb td.m{font-weight:bold;font-size:16px;color:#1f5f2a}
.ctb td.d{color:#8a6a24;font-weight:bold;font-size:13.5px}
.ctb tr.l td{color:#888}.ctb tr.s td{background:#f6f1e3}
.ctb .h{font-size:16px;font-weight:bold;color:#1f5f2a;text-align:center;margin-bottom:3px}
.dec{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.dec div{border-radius:10px;padding:7px 10px;font-size:13.5px;background:#eef5ee;border-left:5px solid #1f5f2a}
.dec div.n{background:#f8f2e2;border-left-color:#b8913a}.dec b{display:block;font-size:15px}
.g150{padding:4px 12px}.g150 img{height:54px}.g150 .t{font-size:17px}.g150 .s{font-size:12px}
.cita{padding:6px 14px}.cita .t{font-size:18px}.cita .s{font-size:13px}.cita .stp{margin-top:4px}.cita .stp div{padding:3px 6px;font-size:12.5px}.cita .stp b.n{display:inline;font-size:15px;margin-right:4px}
.top img{height:60px}.hl{padding:6px 12px}.hl .t{font-size:16px}.hl .s{font-size:13px}
'''
rows=[('l','Precio de lista','<s>$186,900</s><br><small>36 × $5,195.82</small>','<s>$162,200</s><br><small>36 × $4,509.16</small>','$24,700 menos'),
 ('s','💳 T. crédito 48 meses','48 × $2,514.06','48 × $2,290.78','$223 menos al mes'),
 ('','💳 T. crédito 36 meses','36 × $3,186.93','36 × $2,903.90','$283 menos al mes'),
 ('','📅 35 meses · enganche 15%','$15,887.30<br>+ 35 × $2,573.74','$14,476.35<br>+ 35 × $2,345.17','$229 menos al mes'),
 ('','📅 35 meses · enganche 20%','$21,183.06<br>+ 35 × $2,414.87','$19,301.80<br>+ 35 × $2,200.41','$214 menos al mes'),
 ('','💵 3 exhibiciones','3 × $33,225.01','3 × $30,274.31','$2,951 menos c/u'),
 ('s','💵 Contado · mayor ahorro','$99,685','$90,832','$8,853 menos')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td class="m">{x}</td><td class="d">{d}</td></tr>' for c,a,b,x,d in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:7px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">⏳ PREVENTA · PRECIOS 2026 SOLO HASTA EL JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · en enero aplica precio nuevo</small></div>
<div class="hero"><div class="b" style="font-size:38px">Universal Pro: <span>¿3er servicio o nicho?</span></div><div class="c">Contrate 2 servicios y elija su regalo · mismos plazos, usted decide qué necesita su familia</div></div>
<div class="cmp">
<div class="o"><div class="ph"><img src="ataudes/legatum.jpg"><div class="lb">🎁 Opción A · 2 + 1 de regalo</div></div><div class="bd"><b class="t">3 servicios Universal Pro</b>Protege a <b>3 personas</b> · el 3º es de regalo y 100% transferible · sin cuota anual</div></div>
<div class="o n"><div class="ph"><img src="fotos_nogalar/nichos_madera_cristal.jpg"><div class="lb">🎁 Opción B · nicho de regalo</div></div><div class="bd"><b class="t">2 servicios Universal Pro + nicho 2 urnas</b>Mausoleo Nogalar, piso 5, nivel inferior · <b>a perpetuidad</b> con 2 ceremonias de depósito</div></div>
</div>
<div class="ctb"><div class="h">COMPARE LAS FORMAS DE PAGO · DESDE PRECIO DE LISTA</div><table><tr><th>Forma de pago</th><th>A · 3 servicios</th><th class="n">B · 2 servicios + nicho</th><th>Opción B</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">✅ Las dos: sala 40 personas · ataúd de metal o madera · urna · Ambivalente · se usan al 50% / 75% / 100% pagado</div><div class="s">✈️ <b>+ Certificado Vacacional Royal Holiday de obsequio</b> con tarjeta de crédito · <b>certificados limitados</b> · 4 días / 3 noches todo incluido (cuota de reservación desde $3,999) · 📝 Anexo de beneficiarios en cada contrato</div></div>
<div class="dec"><div><b>Elija A si…</b>hay una tercera persona que proteger (papá, mamá o un hijo): por $223 más al mes a 48 meses.</div><div class="n"><b>Elija B si…</b>su familia elegiría cremación y aún no tiene dónde reposarían las cenizas.</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · sin pago ni compromiso · le respeta precio y regalo 30 días</div>
 <div class="stp"><div><b class="n">🏛️ Visítenos</b>Mié 23 9:00–16:00 · <b>jue 24 9:00–13:00</b> · sáb 26 9:00–13:00, con folio y cita</div><div><b class="n">💻 O en línea</b>Correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular</div><div><b class="n">✅ Sin riesgo</b>Solo se carga el primer pago · <b>5 días hábiles</b> para cancelar</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1/MIN1): A claves 827292 ×3; B claves 827292 ×2 + 827304. Precios sujetos a confirmación en su folio y a disponibilidad. Certificado vacacional: titular del contrato, sujeto a disponibilidad y a las condiciones de Royal Holiday. Opción B: mantenimiento anual del nicho ($1,150) y conservación ($900) desde los 6 meses o al primer uso. No incluye: derechos y trámites, flores, oficios religiosos, traslados foráneos.</div>
</div></body></html>'''
open('comparativo_universal_2mas1_vs_nicho_22dic.html','w').write(H)
