# Versiones SIN FECHA (hasta el 31-dic) de las imágenes de apoyo del flujo de cierre: folio hasta el 31-dic,
# horario lunes a jueves 31 9:00–16:00 y WhatsApp temporal 81 8113 0365.
J={
 'papas_opcion2_nogalar_24dic':[
  ('su folio le respeta esta propuesta 30 días','su folio le respeta esta propuesta hasta el 31 de diciembre'),
  (' · precio respetado 30 días',' · precio respetado hasta el 31 de diciembre'),
  ('sáb 26 9:00–13:00 · 28 al 31 9:00–16:00','lunes a jueves 31 · 9:00–16:00')],
 'nogalar_3personas_familia_24dic':[
  ('Previsión Familiar · Jueves 24 de diciembre','Previsión Familiar · Diciembre 2026'),
  ('su folio le respeta esta propuesta 30 días','su folio le respeta esta propuesta hasta el 31 de diciembre'),
  ('jue 24 hasta 13:00 · sáb 26 9:00–13:00 · 28–31 9:00–16:00','lunes a jueves 31 · 9:00–16:00'),
  ('Le respeta el precio <b>30 días</b>','Le respeta el precio <b>hasta el 31 de diciembre</b>'),
  ('Firma desde su celular · solo se carga el primer pago','Firma presencial en Nogalar o en línea desde su celular · solo se carga el primer pago')],
 'nichos_preventa_150_nogalar_24dic':[
  ('⏳ QUEDAN 7 DÍAS · PRECIO DE PREVENTA 2026 HASTA EL JUEVES 31 ⏳','⏳ ÚLTIMOS DÍAS · PRECIO DE PREVENTA 2026 SOLO HASTA EL JUEVES 31 ⏳'),
  ('<b>Sáb 26 9:00–13:00</b> · 28 al 31 9:00–16:00, con folio y cita','<b>Lunes a jueves 31 · 9:00–16:00</b>, con folio y cita'),
  ('respeta precio <b>30 días</b>','respeta precio <b>hasta el 31 de diciembre</b>'),
  ('<b class="n">🏛️ Conózcalo</b><b>Lunes a jueves 31 · 9:00–16:00</b>, con folio y cita','<b class="n">🏛️ Presencial</b>Conózcalo y firme en Nogalar: <b>lunes a jueves 31 · 9:00–16:00</b>, con folio y cita'),
  ('Preventa de nichos · quedan 7 días · hasta el jueves 31','Preventa de nichos · últimos días · hasta el jueves 31')],
 'nicho4_3niveles_150_nogalar_22dic':[
  ('su folio le aparta el lugar y el precio hasta 30 días','su folio le aparta el lugar y el precio hasta el 31 de diciembre'),
  ('Mié 23 9–16 · <b>jue 24 9–13</b> · sáb 26 9–13, con folio y cita','<b>Lunes a jueves 31 · 9:00–16:00</b>, con folio y cita'),
  ('WhatsApp 81 1627 6206','WhatsApp 81 8113 0365'),
  ('<b class="n">🏛️ Elija su lugar en persona</b><b>Lunes a jueves 31 · 9:00–16:00</b>, con folio y cita','<b class="n">🏛️ Presencial</b>Elija su lugar y firme en Nogalar: <b>lunes a jueves 31 · 9:00–16:00</b>, con folio y cita')],
}
for f,reps in J.items():
    s=open(f+'.html').read()
    for a,b in reps:
        assert a in s,(f,a[:50]); s=s.replace(a,b)
    assert '30 días' not in s,f
    open(f.rsplit('_',1)[0]+'_cierre.html','w').write(s)
    print(f.rsplit('_',1)[0]+'_cierre')
