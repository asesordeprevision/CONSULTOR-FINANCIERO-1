# Respuesta opción 3 "A 3 o más familiares" (bienvenida 81 8113 0365): 3 Esencial vs Universal/Premier 2+1, Nogalar, formato "150 años"
import subprocess
subprocess.run(['python3','gen_3personas_familia_17dic.py'],check=True)
s=open('nogalar_3personas_familia_17dic.html').read()
R=[('Previsión Familiar · Jueves 17 de diciembre','Previsión Familiar · Jueves 24 de diciembre'),
 ('<div class="a">Para usted, su esposo y su hija</div>','<div class="a">Para 3 o más integrantes de su familia</div>'),
 ('Visita sin compromiso con folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita',
  'Visita sin compromiso con folio y cita: jue 24 hasta 13:00 · sáb 26 9:00–13:00 · 28–31 9:00–16:00 · o firma en línea'),
 ('WhatsApp 81 1627 6206','WhatsApp 81 8113 0365'),
 ('agencias de su categoría o inferior','red de 24 agencias Gayosso'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nogalar_3personas_familia_24dic.html','w').write(s)
