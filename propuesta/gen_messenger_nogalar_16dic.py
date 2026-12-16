# Respuesta por Messenger a leads de la FRÍA A/B (2 Esencial + nicho de regalo), base propuesta del 14-dic, fecha 16-dic
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_14dic.py'],check=True)
s=open('propuesta_nogalar_14dic.html').read()
R=[('Previsión Familiar · Lunes 14 de diciembre','Previsión Familiar · Miércoles 16 de diciembre'),
('<div class="a">Protección completa para 2 integrantes de su familia</div>','<div class="a">Gracias por su mensaje · así protege a 2 integrantes de su familia</div>'),
('<div class="w">WhatsApp 81 1627 6206</div>','<div class="w" style="font-size:22px">Messenger o WhatsApp 81 1627 6206</div>')]
for a,b in R:
    assert a in s, a
    s=s.replace(a,b)
open('messenger_nogalar_16dic.html','w').write(s)
