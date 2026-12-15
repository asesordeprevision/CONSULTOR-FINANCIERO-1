# Urgencia de preventa: 1 servicio, 3 categorías, Nogalar, formato "150 años"
import subprocess
subprocess.run(['python3','gen_1servicio_3cat_150_12dic.py'],check=True)
s=open('nogalar_1servicio_3cat_150_12dic.html').read()
R=[('Previsión Familiar · Sábado 12 de diciembre de 2026','Previsión Familiar · Martes 15 de diciembre'),
 ('★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small>',
  '⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · Nueva casa funeraria Gayosso en San Nicolás · en enero aplica precio nuevo</small>'),
 ('<div class="a">Gracias por su mensaje · si solo necesita proteger a 1 persona</div>','<div class="a">Lo primero que su familia ocupa es el servicio funerario</div>'),
 ('<div class="b" style="font-size:40px">1 servicio · <span>elija su categoría</span></div>','<div class="b" style="font-size:40px">1 servicio · <span>déjelo resuelto hoy</span></div>'),
 ('<div class="t">⬆️ Universal: +$322 al mes vs Esencial · Premier a 48 m: +$60 vs Universal a 36 m</div>',
  '<div class="t">⏳ Después del 31 de diciembre esta propuesta ya no se repite</div>'),
 ('<div class="s">¿Son 2 personas? 2 Esencial Pro',
  '<div class="s">Universal +$322/mes vs Esencial · Premier a 48 m solo +$60 vs Universal a 36 m · ¿Son 2? 2 Esencial Pro'),
 ('desde 48 × $1,816.24 · Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)','desde 48 × $1,816.24'),
 ('<div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>',
  '<div class="t">📅 Aparte HOY su folio · quedan pocos</div><div class="s">Visita sin compromiso con folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita</div>'),
 ('Messenger o WhatsApp 81 1627 6206','WhatsApp 81 1627 6206'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nogalar_1servicio_3cat_urgencia_15dic.html','w').write(s)
