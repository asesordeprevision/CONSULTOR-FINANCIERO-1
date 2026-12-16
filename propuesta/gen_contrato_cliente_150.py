# Lámina "Lo que su contrato le garantiza" (contrato PROFECO 3692-2022), formato "150 años", sin precios
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.sec{border:3px solid #2e7d32;border-radius:14px;overflow:hidden;background:#fff}
.sec.g{border-color:#c9a24a}
.sec .h{background:#2e7d32;color:#fff;font-size:16.5px;font-weight:bold;padding:5px 12px}
.sec.g .h{background:linear-gradient(135deg,#8a6420,#c9a24a)}
.sec ul{padding:6px 12px 8px}
.sec li{list-style:none;font-size:13.3px;line-height:1.3;padding-left:19px;position:relative;margin-bottom:3px}
.sec li:before{content:"✔";position:absolute;left:0;color:#2e7d32;font-weight:bold}
.sec li b{color:#1f5f2a}
.fig{display:flex;gap:7px;padding:7px 10px 9px}
.fig div{flex:1;background:#eef6ef;border-radius:10px;padding:6px 8px;font-size:12.6px;line-height:1.3}
.fig b{display:block;font-size:14.5px;color:#1f5f2a;margin-bottom:1px}
.pct{display:flex;gap:6px;padding:7px 10px 0}
.pct div{flex:1;background:#fff8e1;border:2px solid #e6c66e;border-radius:10px;text-align:center;font-size:12.3px;padding:4px 3px;line-height:1.25}
.pct b{display:block;font-size:16px;color:#6b4c10}
.nog{margin:0 10px 9px;background:linear-gradient(135deg,#1f5f2a,#2e7d32);color:#fff;border:3px solid #e6c66e;border-radius:12px;padding:7px 12px;font-size:13.3px;line-height:1.35}
.nog b{color:#ffe08a}
.noinc{background:#fdecea;border:2px solid #c62828;border-radius:12px;padding:7px 12px;font-size:12.8px;line-height:1.35}
.noinc b{color:#b71c1c}
.wrap>*{flex-shrink:0}
.sec li{break-inside:avoid}
.g150{padding:5px 12px}.g150 img{height:62px}.g150 .s{font-size:12.5px}
.cita{padding:7px 14px}.cita .t{font-size:19px}.cita .stp{margin-top:5px}.cita .stp div{padding:4px 6px;font-size:12.8px}.cita .stp b.n{display:inline;font-size:16px;margin-right:4px}
.top img{height:62px}
'''
G=[('Protección del titular','si falta antes de terminar de pagar, se condona su servicio y su espacio (al corriente, 25% pagado, 90 días, 18–60 años al firmar)'),
 ('Precio congelado','el monto no cambia sin su consentimiento por escrito'),
 ('Sin intereses','el total ya incluye todo pagando a tiempo'),
 ('Pagos anticipados','o liquidar antes, sin penalización'),
 ('5 días hábiles','para cancelar con devolución íntegra'),
 ('Sala garantizada','si ese día no hay sala, otra agencia Gayosso de igual o mejor categoría, sin costo'),
 ('Sin cobros sorpresa','nada que usted no haya autorizado ni servicios que no pidió'),
 ('Si Gayosso no cumple','le devuelve lo pagado más 48%')]
gl=''.join(f'<li><b>{a}:</b> {b}</li>' for a,b in G)
H=head+'''</style></head><body><div class="wrap" style="gap:9px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">GRUPO GAYOSSO · MONTERREY</div><div class="d">Previsión Familiar · Guía para el cliente</div></div></div>
<div class="rib">★ CONTRATO REGISTRADO ANTE PROFECO · No. 3692-2022 ★<small>El mismo contrato para servicios, nichos y propiedad · texto distinto al registrado no tiene validez</small></div>
<div class="hero"><div class="b" style="font-size:42px">Lo que su contrato <span>le garantiza</span></div></div>
<div class="sec"><div class="h">🔒 SUS GARANTÍAS POR ESCRITO</div><ul style="columns:2;column-gap:18px">'''+gl+'''</ul></div>
<div class="sec g"><div class="h">👥 USTED DECIDE QUIÉN LO USA · Anexo de Beneficiarios en cada contrato</div><div class="fig">
<div><b>Usuarios</b>Quienes recibirán los servicios. Los cambia sin costo cuantas veces quiera; ya designados, no hace falta que usted esté presente.</div>
<div><b>Titular sustituto</b>Mayor de edad que, si usted falta, decide el uso y nombra usuarios. Lo administra; no puede quedarse con el contrato ni venderlo.</div>
<div><b>Beneficiarios</b>Hasta 2 personas, en el orden que usted elija, que pueden quedarse con el contrato si usted fallece. Firman su aceptación.</div>
</div><div style="font-size:12.8px;padding:0 12px 8px;color:#444">Y el contrato es suyo: puede cederlo completo a otra persona, estando al corriente, pagando el 10% del precio vigente.</div></div>
<div class="sec"><div class="h">📅 CUÁNDO Y CÓMO SE USA</div>
<div style="font-size:13.3px;padding:6px 12px 0;line-height:1.35">✔ <b style="color:#1f5f2a">Desde el día 15 de la firma</b> se usa a precio de previsión (antes, se trata como uso inmediato y se abona lo pagado) · servicio 24 h, 365 días</div>
<div class="pct"><div><b>100%</b>1 servicio</div><div><b>50% · 100%</b>2 servicios o nicho de 2 urnas</div><div><b>50% · 75% · 100%</b>3 servicios o paquete con nicho</div><div><b>100%</b>capillas y jardines privados</div></div>
<div style="font-size:13.3px;padding:6px 12px 7px;line-height:1.35">💡 <b style="color:#1f5f2a">Si aún no llega al porcentaje, no liquida todo:</b> cubre solo lo que falte, se abona a las últimas mensualidades y sigue pagando normal.</div>
<div class="nog">🏛️ <b>Mientras Nogalar abre:</b> si se necesitara antes, el servicio se presta en <b>Capillas Marianas</b> con las mismas condiciones; y si lleva nicho, se le asigna uno equivalente en Marianas y Gayosso reubica las urnas a Nogalar <b>a su costo</b>.</div></div>
<div class="sec g"><div class="h">♾️ SI LLEVA NICHO O PROPIEDAD</div><ul style="columns:2;column-gap:18px">
<li><b>A perpetuidad:</b> al liquidar recibe su Título de Derecho de Uso y su Constancia de Pago Total</li>
<li><b>Lugar en construcción:</b> listo en máximo 180 días o Gayosso le paga una pena</li>
<li><b>Cuota anual de mantenimiento:</b> desde los 6 meses o el primer uso; estar al corriente protege su perpetuidad</li>
<li><b>Su protección:</b> cubre el servicio y el espacio del titular; los demás lugares siguen su plan</li></ul></div>
<div class="noinc"><b>✖ No incluye (se paga aparte el día que se necesite):</b> derechos y permisos de gobierno (inhumación, cremación, traslado), gestión del acta de defunción, apertura y cierre de nicho o fosa, grabado de lápida, cuota de mantenimiento, flores, oficios religiosos y traslados a otro estado. Gayosso le asesora; la gestión y el pago corren por cuenta de la familia.</div>
'''+s[s.index('<div class="g150">'):s.index('<div class="cita">')]+'''<div class="cita"><div class="t">📝 Aparte su folio y revise su contrato con calma</div>
 <div class="stp"><div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le llega su contrato al correo para leerlo completo</div><div><b class="n">3</b>Firma electrónica con la misma validez que la firma a mano</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Resumen informativo del Contrato de prestación de servicios funerarios a futuro de Grupo Gayosso, S.A. de C.V. (PROFECO 3692-2022, 23-ago-2022). En caso de diferencia prevalece el texto del contrato y su Anexo Descriptivo. Multiplaza y ambivalencia según la categoría contratada. Mora 3% mensual; cancelación después de 5 días hábiles con pena de 48% de lo pagado. Valide a su asesor en gayossocatrinas.com/951848-2</div>
</div></body></html>'''
open('contrato_lo_que_debe_saber_150.html','w').write(H)
