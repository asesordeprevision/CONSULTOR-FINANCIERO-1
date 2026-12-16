# Papá y mamá: Universal vs Premier 2+1 Nogalar, todas las formas confirmadas, formato 150 años
src=open('gen_nicho4_150_dic.py').read()
exec(src[:src.rindex('# ---------- A')])
cards=[card('','Universal Pro · 3 servicios','2 + 1','$186,900 · 36 × $5,195.82','$2,514.06','al mes · T. crédito 48 m','Menos de $28 diarios por persona',
  ['⭐ Enganche 20%: <b>$21,183.06</b> + 35 × <b>$2,414.87</b>','📆 Enganche 15%: <b>$15,887.30</b> + 35 × <b>$2,573.74</b>','💵 Contado <b>$99,685</b> o 3 × <b>$33,225.01</b>','💳 T. crédito 36 m: <b>36 × $3,186.93</b>'],'','🎁 2 a lista cuestan $124,600: el 3º es de regalo'),
 card('p best','⭐ Premier Pro · 3 servicios','LA MÁS COMPLETA','$246,900 · 36 × $6,863.82','$3,321.14','al mes · T. crédito 48 m','Menos de $37 diarios por persona',
  ['⭐ Enganche 20%: <b>$27,983.40</b> + 35 × <b>$3,190.11</b>','📆 Enganche 15%: <b>$20,987.55</b> + 35 × <b>$3,399.98</b>','💵 Contado <b>$131,686.58</b> o 3 × <b>$43,891.14</b>','💳 T. crédito 36 m: <b>36 × $4,210.02</b>'],'','🎁 2 a lista cuestan $164,600: el 3º es de regalo')]
H=head2+'</style></head><body><div class="wrap" style="gap:9px">'+top+'''
<div class="hero"><div class="a">Plan para papá y mamá</div><div class="b" style="font-size:40px">Ellos dos protegidos <span>+ 1 de regalo</span></div><div class="c">Promoción 2 + 1 en Universal Pro y Premier Pro · precio de preventa 2026 hasta el 31 de diciembre</div></div>
'''+fotos.format(h=130,f3='capilla_altar_cruz.jpg',l3='Capilla').replace('nichos_madera_cristal.jpg','sala_catafalco_plantas.jpg').replace('Nichos de madera y cristal','Salas de velación')+'<div class="grid2">'+''.join(cards)+'''</div>
<div class="cmp"><b class="t">¿Y el 3er servicio?</b> Queda a nombre del titular y usted decide quién lo usa: un hermano, un suegro o usted mismo. Se designa y se cambia <b>sin costo</b>. Con 2 servicios sueltos pagaría más que por los 3.</div>
<div class="cmp"><b class="t">¿Cuál les conviene?</b> Papá y mamá viven en Monterrey → <b>Universal</b>. Viajan o tienen familia fuera → <b>Premier</b>: Multiplaza, Sala Premier 60 personas y ataúd de lujo por <b>$807 más al mes</b>.</div>
<div class="ben"><div><b>Ambivalente</b>inhumación o cremación</div><div><b>Precio congelado</b>sin intereses pagando a tiempo</div><div><b>Uso con enganche 20%</b>1º en el pago 14 · 2º en el 25</div><div><b>Protección del titular</b>condona su servicio desde el pago 3</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso Nogalar: Universal 827292 ×3 y Premier 827294 ×3; vigencia al 31-dic-2026, sujeto a disponibilidad. Enganche 20% o 15% con 35 mensualidades (crédito o débito). Uso del contrato 50% / 75% / 100% pagado. Protección del titular: al corriente, 25% pagado, 90 días desde la firma y 18–60 años al firmar. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: oficios religiosos, flores, trámites y derechos, traslados foráneos.</div>
</div></body></html>'''
open('papa_mama_2mas1_150_nogalar_dic.html','w').write(H)
