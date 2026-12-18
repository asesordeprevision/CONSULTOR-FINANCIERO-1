# Nichos Mausoleo Nogalar 18-dic: prospecto que pregunta "¿manejan solo nicho para cenizas y costos?"; catálogo completo + perpetuidad, formato "150 años"
import subprocess
subprocess.run(['python3','gen_nichos_perpetuidad_17dic.py'],check=True)
s=open('nichos_perpetuidad_150_nogalar_17dic.html').read()
R=[('Previsión Familiar · Jueves 17 de diciembre','Previsión Familiar · Viernes 18 de diciembre'),
 ('<div class="a">Quedan pocos días de preventa</div>','<div class="a">Sí, nicho solo para cenizas · quedan 13 días de preventa</div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nichos_solo_150_nogalar_18dic.html','w').write(s)
