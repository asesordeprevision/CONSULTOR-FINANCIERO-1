# Propuesta del día 19-dic: 2 Esencial + nicho de regalo (versión con garantías del contrato y certificado limitado), con la fecha
import subprocess
subprocess.run(['python3','gen_esencial2_nicho_contrato_150_dic.py'],check=True)
s=open('esencial2_nicho_contrato_150_dic.html').read()
a='Previsión Familiar · Diciembre 2026'
assert a in s, a
s=s.replace(a,'Previsión Familiar · Sábado 19 de diciembre')
open('propuesta_nogalar_19dic.html','w').write(s)
