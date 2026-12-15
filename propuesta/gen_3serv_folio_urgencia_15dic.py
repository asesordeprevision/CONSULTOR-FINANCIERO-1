# Folio apartado con urgencia de preventa: 3 Esencial vs Universal/Premier 2+1, Nogalar, formato "150 años"
import subprocess
subprocess.run(['python3','gen_3serv_3cat_150_dic.py'],check=True)
s=open('nogalar_3serv_3cat_150_dic.html').read()
R=[('Previsión Familiar · Diciembre 2026','Previsión Familiar · Martes 15 de diciembre'),
 ('★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small>',
  '⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · en enero, precio nuevo</small>'),
 ('<div class="a">Usted necesita proteger a 3 personas</div>','<div class="a">Folio apartado para 3 personas · quedan pocos</div>'),
 ('<div class="hl"><div class="t">⬆️ Por solo $175 más al mes: Universal, con el 3º de regalo</div>',
  '<div class="hl"><div class="t">💵 Mayor descuento de contado: hasta $115,213 (47%) · con folio se congela hoy</div>'),
 ('<div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>',
  '<div class="t">📅 Aparte HOY su folio: correo + INE, sin pago ni compromiso</div><div class="s">Visita sin compromiso con folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita</div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace('Universal vs 3 Esencial: +$175/mes','Universal con el 3º de regalo vs 3 Esencial: +$175/mes')
open('nogalar_3serv_folio_urgencia_15dic.html','w').write(s)
