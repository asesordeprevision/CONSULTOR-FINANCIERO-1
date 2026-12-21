# Oferta de preventa 3 categorías Nogalar con todas las mejoras al 21-dic (certificado limitado, anexo, cita con correo, 24 agencias, garantías del contrato)
import subprocess
subprocess.run(['python3','gen_3cat_preventa_16dic.py'],check=True)
s=open('nogalar_3cat_preventa_16dic.html').read()
R=[('Previsión Familiar · Miércoles 16 de diciembre','Previsión Familiar · Lunes 21 de diciembre'),
 ('Preventa con precio 2026 · quedan 15 días','Preventa con precio 2026 · último día: jueves 31'),
 ('<b>Multiplaza:</b> agencias de su categoría o inferior','<b>Multiplaza:</b> red de 24 agencias Gayosso en México'),
 ('<div class="s">🎁 El 3º de regalo es 100% transferible: usted decide quién lo usa, sin costo · Universal: +$955/mes vs 2 Esencial (48 m) · Premier: +$807/mes vs Universal · Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)</div>',
  '<div class="s">🎁 El 3º de regalo es 100% transferible · Universal +$955/mes vs 2 Esencial · Premier +$807/mes vs Universal (48 m)<br>✈️ + Certificado Vacacional Royal Holiday de obsequio con tarjeta de crédito · <b>certificados limitados</b> (reservación desde $3,999)<br>🔒 Precio congelado · sin intereses · 📝 Anexo de beneficiarios en cada contrato · 🏛️ Si Nogalar aún no abre, su servicio se da en Capillas Marianas</div>'),
 ('<div class="t">📅 Aparte HOY su folio · quedan pocos</div>','<div class="t">📅 Separe su cita con su correo electrónico</div>'),
 ('<div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta el precio <b>30 días</b></div>',
  '<div><b class="n">1</b>Su <b>correo</b>: separamos día y hora</div><div><b class="n">2</b>Su <b>INE</b>: validamos su folio y le recibimos · <b>sin pago ni compromiso</b>, precio respetado 30 días</div>'),
 ('Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio.',
  'Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio. Capilla y oficios religiosos se contratan al momento, si la familia los desea. Certificado vacacional: titular del contrato, sujeto a disponibilidad y a las condiciones de Royal Holiday.'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nogalar_3cat_preventa_21dic.html','w').write(s)
