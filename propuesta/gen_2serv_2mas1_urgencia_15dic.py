# Urgencia preventa 2026: 2 Esencial vs Universal/Premier 2+1, Nogalar, martes 15-dic
import subprocess
subprocess.run(['python3','gen_2serv_2mas1_urgencia_14dic.py'],check=True)
s=open('nogalar_2serv_2mas1_urgencia_14dic.html').read()
a='Previsión Familiar · Lunes 14 de diciembre'
assert a in s
s=s.replace(a,'Previsión Familiar · Martes 15 de diciembre')
open('nogalar_2serv_2mas1_urgencia_15dic.html','w').write(s)
