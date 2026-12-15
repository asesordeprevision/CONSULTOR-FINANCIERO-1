# Universal Pro 2+1 Nogalar (827292 x3) enfocado en ENGANCHE 20% (D020), formato "150 años". Base: gen_esencial1_nicho_sup_150_dic.py (CSS)
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.jt{display:flex;gap:10px}
.jt{height:132px}
.jt .ph{width:230px;border-radius:12px;overflow:hidden;position:relative}
.jt .ph img{width:100%;height:100%;object-fit:cover}
.jt .ph .lb{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:bold;padding:16px 8px 6px;text-align:center}
.jt .tb{flex:1}
.tbl td,.tbl th{padding:3px 8px}
.tbl table{font-size:14.5px}
.tbl td.m{font-size:17px}
.hero .a{font-size:17px}
.inc2>div{padding:5px 10px;font-size:12.5px;line-height:1.3}
.hl .t{font-size:17px}
.big{display:flex;align-items:center;justify-content:center;gap:22px;background:linear-gradient(135deg,#1b5e20,#2e7d32);color:#fff;border-radius:14px;padding:12px 16px;border:3px solid #c9a227}
.big .l{font-size:22px;text-decoration:line-through;opacity:.75}
.big .p{font-size:54px;font-weight:900;color:#ffe082;line-height:1}
.big .x{font-size:16px;line-height:1.3}
'''
rows=[('l','Precio de lista (3 servicios)','<s>$186,900.03</s>','36 × $5,195.82','—'),
 ('s','⭐ 35 meses · enganche 20% <span class="tg">RECOMENDADA</span>','$21,183.06 + 35 × $2,414.87','precio $105,915 · $2,781 menos al mes','$80,985 (43%)'),
 ('','📅 35 meses · enganche 15%','$15,887.30 + 35 × $2,573.74','mismo precio $105,915','$80,985 (43%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$99,685.00','$33,228 por persona · listos desde el día 15','$87,215 (47%)'),
 ('','💵 3 exhibiciones','3 × $33,225.01','al mismo precio de contado','$87,215 (47%)'),
 ('','🗓️ Contado diferido','1ª mensualidad hoy','55 días para liquidar a precio de contado','$87,215 (47%)'),
 ('','💳 T. crédito 48 m sin enganche','48 × $2,514.06','precio $120,868','$66,032 (35%)'),
 ('','💳 T. crédito 36 m sin enganche','36 × $3,186.93','precio $114,638','$72,262 (39%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:8px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Previsión Familiar · Martes 15 de diciembre</div></div></div>
<div class="rib">⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · en enero aplica precio nuevo</small></div>
<div class="hero"><div class="a">Servicio completo para 3 integrantes de su familia, a una mensualidad cómoda</div><div class="b" style="font-size:42px">Universal Pro 2 + 1 · <span>¡el 3º de regalo!</span></div><div class="c">Paga menos que solo 2 a precio de lista (<s>$124,600</s>) · Ambivalente · 100% transferible</div></div>
<div class="big"><div class="l">$186,900.03</div><div><div style="font-size:16px">Enganche 20%: <b>$21,183.06</b> y</div><div class="p">$2,414.87<span style="font-size:20px"> /mes</span></div></div><div class="x">35 mensualidades<br>Ahorra <b>$80,985 (43%)</b><br>&lt; $27 diarios por persona</div></div>
<div class="jt"><div class="ph"><img src="fotos_nogalar/sala_catafalco_plantas.jpg"><div class="lb">Nogalar · San Nicolás</div></div>
<div class="tb inc2" style="flex-direction:column;gap:7px"><div><b class="t">Cada uno de sus 3 servicios incluye</b>Sala de velación 24 h (40 personas) · ataúd de metal o madera cat. Universal · urna de madera · ataúd de presentación · embalsamado y arreglo estético · cafetería básica · traslados locales</div>
<div><b class="t">Ventajas de su plan</b><b>Ambivalente</b> (inhumación o cremación) · servicio en agencia Gayosso de su plaza · 100% transferible</div></div></div>
<div class="tbl"><div class="h">FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">🎯 ¿Por qué 20% de enganche? Su plan avanza más rápido</div><div class="s">Protección del titular desde el pago 3 (+90 días) · 1er servicio disponible en el pago 14, 2º en el 25, 3º al liquidar · $159 menos al mes que con 15% · a 48 meses sin enganche, el 1º se usa hasta el pago 25</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita · L–V 9:00–16:00 · sáb 9:00–13:00</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta esta propuesta <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular y se carga solo el enganche</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Marianas Nogalar (FCN1), clave 827292 ×3, promoción 3 Universal Pro; precios sujetos a confirmación en su folio. Contado diferido: monto de la 1ª mensualidad según Cotizador. Uso antes de liquidar: 50% / 75% / 100%; protección del titular con 25% pagado, 90 días y 18–60 años al firmar. No incluye: derechos y trámites, flores, oficios religiosos, traslados foráneos, embalsamamiento clínico. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.</div>
</div></body></html>'''
open('universal2mas1_enganche20_150_nogalar_dic.html','w').write(H)
