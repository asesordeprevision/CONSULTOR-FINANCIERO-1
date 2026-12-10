# Oferta 2+1 Nogalar (Universal y Premier), formato 150 años
src=open('gen_nicho4_150_dic.py').read()
exec(src[:src.rindex('# ---------- A')])
cards=[card('','Universal Pro · 3 servicios','2 + 1','$186,900 · 36 × $5,195.82','$2,514.06','al mes · T. crédito 48 m','Menos de $28 diarios por persona',
  ['💵 Contado <b>$99,685</b> o 3 pagos de <b>$33,225.01</b>','💳 T. crédito 36 m: <b>36 × $3,186.93</b>','✅ Ahorro de contado $87,215 (47%)'],'','🎁 Paga menos que 2 a lista ($124,600): el 3º de regalo'),
 card('p best','⭐ Premier Pro · 3 servicios','LA MÁS COMPLETA','$246,900 · 36 × $6,863.82','$3,321.14','al mes · T. crédito 48 m','Menos de $37 diarios por persona',
  ['💵 Contado <b>$131,686.58</b>','💳 T. crédito 36 m: <b>36 × $4,210.02</b>','✅ Ahorro de contado $115,213 (47%)'],'','🎁 Paga menos que 2 a lista ($164,600): el 3º de regalo')]
H=head2+'</style></head><body><div class="wrap" style="gap:10px">'+top+'''
<div class="hero"><div class="a">Proteja a 3 integrantes de su familia</div><div class="b" style="font-size:42px">Contrate 2 y <span>el 3º es de regalo</span></div><div class="c">Promoción 2 + 1 en Universal Pro y Premier Pro · precios 2026</div></div>
'''+fotos.format(h=150,f3='fachada_plaza_gayosso2.jpg',l3='Plaza de acceso').replace('nichos_madera_cristal.jpg','sala_catafalco_frente.jpg').replace('Nichos de madera y cristal','Instalaciones Nogalar')+'<div class="grid2">'+''.join(cards)+'''</div>
<div class="cmp"><b class="t">¿Cuál le conviene?</b> Familia en Monterrey → <b>Universal</b>. Alguien vive o viaja fuera → <b>Premier</b>: Multiplaza, Sala Premier y ataúd de lujo por <b>$807 más al mes</b>. ¿Son 2 personas? El 3er servicio es 100% transferible a otro familiar.</div>
<div class="inc2"><div><b class="t">Cada servicio Universal Pro</b>Sala de velación 24 h (40 personas) · ataúd de metal o madera y urna de madera cat. Universal · embalsamado y arreglo estético · cafetería · traslados locales · agencia de su plaza</div>
<div><b class="t">Cada servicio Premier Pro</b>Sala Premier 24 h (60 personas) · ataúd y urna de lujo cat. Premier · 1 copia de acta de defunción · <b>Multiplaza:</b> agencias Gayosso de su categoría o inferior en el país</div></div>
<div class="ben"><div><b>Ambivalente</b>inhumación o cremación</div><div><b>100% transferible</b>usuarios sin costo</div><div><b>Precio congelado</b>sin intereses pagando a tiempo</div><div><b>🎁 Certificado</b>vacacional con T. de crédito</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso: Universal 827292 ×3 (Nogalar); Premier 827294 ×3. Promoción 2 + 1 vigente al 31-dic-2026 solo en Universal y Premier, sujeta a disponibilidad. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: oficios religiosos, flores, trámites y derechos, traslados foráneos. Uso del contrato: 50% / 75% / 100% pagado.</div>
</div></body></html>'''
open('promo_2mas1_150_nogalar_dic.html','w').write(H)
