# Propuesta del día 15-dic para leads de la FRÍA A/B (2 Esencial + nicho de regalo), copia del 14-dic con la fecha
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_14dic.py'],check=True)
s=open('propuesta_nogalar_14dic.html').read()
a='Previsión Familiar · Lunes 14 de diciembre'
assert a in s, a
s=s.replace(a,'Previsión Familiar · Miércoles 16 de diciembre')
open('propuesta_nogalar_16dic.html','w').write(s)
