# Jardín privado (Jardines del Descanso, CJ04, 824751) en formato "150 años" de diciembre
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.jt{display:flex;gap:10px}
.jt .ph{width:330px;border-radius:12px;overflow:hidden;position:relative}
.jt .ph img{width:100%;height:100%;object-fit:cover}
.jt .ph .lb{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:bold;padding:16px 8px 6px;text-align:center}
.jt .tb{flex:1}
'''
rows=[('l','Precio de lista','$350,300.01','36 × $9,738.34','—'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$280,240.01','$70,060 por lugar','$70,060 (20%)'),
 ('','📅 35 meses · enganche 20%','$59,551 + 35 × $6,788.81','precio $297,755.01','$52,545 (15%)'),
 ('','📅 12 meses · enganche 15%','$44,663.25 + 11 × $23,016.46','precio $297,755.01','$52,545 (15%)'),
 ('','💳 T. crédito 48 meses sin enganche','48 × $7,067.65','menos de $59 diarios por lugar','$10,509 (3%)')]
tr=''.join(f'<tr class="{c}"><td>{a}</td><td class="m">{b}</td><td>{d}</td><td class="a">{e}</td></tr>' for c,a,b,d,e in rows)
H=head+'''</style></head><body><div class="wrap" style="gap:10px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">JARDINES DEL DESCANSO · MONTERREY</div><div class="d">Previsión Familiar · Diciembre 2026</div></div></div>
<div class="rib">★ PRECIOS 2026 · ÚLTIMO MES PARA APARTAR ★<small>Aparte su folio en diciembre y se le respeta esta propuesta 30 días · lugares limitados</small></div>
<div class="hero"><div class="a">Un espacio propio para toda su familia, a perpetuidad</div><div class="b" style="font-size:40px">Jardín privado · <span>4 gavetas + 4 osarios</span></div><div class="c">Cementerio Jardines del Descanso · Calle de la Meza 7650, La Estanzuela, Monterrey</div></div>
<div class="jt"><div class="ph"><img src="jardin_privado_ficha_foto.jpg"><div class="lb">Jardín privado · imagen representativa</div></div>
<div class="tb inc2" style="flex-direction:column;gap:8px"><div><b class="t">Su jardín privado incluye</b>Terreno a perpetuidad de 2.24 × 2.94 m (7.65 m²) · construcción de 4 gavetas y 4 osarios bajo piso · muros de ladrillo, repisón y tapas de concreto · acabado de pasto o grava<br><b>Servicio de inhumación</b> con preparación del lote, toldo, sillería, descensor automático, alfombra tipo césped, jefe ceremonial y ceremonia</div>
<div><b class="t">Su patrimonio, protegido</b>Título de derecho de uso a perpetuidad con plano de ubicación · precio congelado · sin intereses pagando a tiempo · pagos anticipados sin penalización · 5 días hábiles para cancelar</div></div></div>
<div class="tbl"><div class="h">FORMAS DE PAGO · SIEMPRE DESDE PRECIO DE LISTA</div><table><tr><th>Opción</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>'''+tr+'''</table></div>
<div class="hl"><div class="t">💵 De contado: $70,060 por lugar contra $87,575 a precio de lista</div><div class="s">Con enganche 20% a 35 meses ahorra $52,545 y paga $6,788.81 al mes · la opción más equilibrada</div></div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📅 Aparte hoy su folio a precio 2026</div><div class="s">Visite Jardines del Descanso con cita: le muestro la sección y la ubicación del jardín</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta precio y condiciones <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · precio congelado · 5 días hábiles para cancelar</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Cotizador Gayosso, Cementerio Jardines del Descanso (CJ04), clave 824751 "Paq. jardín privado 4G 4OS"; precios sujetos a confirmación en su folio y a disponibilidad. Uso del jardín con 100% pagado. No incluye: mantenimiento anual ($2,800) y conservación ($1,050), desde los 6 meses o al primer uso; derechos y trámites de inhumación, grabado de lápida. Osarios para restos áridos. Imagen representativa: el producto final puede variar.</div>
</div></body></html>'''
open('jardin_privado_150_dic.html','w').write(H)
