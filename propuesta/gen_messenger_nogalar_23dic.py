# Respuesta por Messenger (23-dic): 2 Esencial + nicho 2 urnas sup de regalo (827291 x2 + 827302), base versión CEO del 22-dic
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_22dic_ceo.py'],check=True)
s=open('propuesta_nogalar_22dic_ceo.html').read()
R=[('Previsión Familiar · Martes 22 de diciembre','Previsión Familiar · Miércoles 23 de diciembre'),
('⏳ QUEDAN 9 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳','⏳ QUEDAN 8 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳'),
('<div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div>','<div class="c">Gracias por su mensaje · nicho para 2 urnas · Mausoleo Nogalar, piso 5</div>'),
('<b class="n">🏛️ Presencial</b>Conozca Nogalar con su folio · <b>L–V 9:00–16:00 · sáb 9:00–13:00</b> en el horario de su cita','<b class="n">🏛️ Presencial</b>Conozca Nogalar con su folio · <b>mié 23 9–16 · jue 24 9–13 · sáb 26 9–13</b> en el horario de su cita'),
('<div class="s">Después le pido su INE para validar su folio · elija cómo contratar</div>','<div class="s">Por Messenger o WhatsApp 81 1627 6206 · después le pido su INE para validar su folio</div>')]
for a,b in R:
    assert a in s, a
    s=s.replace(a,b)
open('messenger_nogalar_23dic.html','w').write(s)
