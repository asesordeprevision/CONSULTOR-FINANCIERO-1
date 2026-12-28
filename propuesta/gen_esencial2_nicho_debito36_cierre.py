# 2 Esencial + nicho 2 urnas sup de regalo, Nogalar, DÉBITO 36 sin enganche: versión de cierre (folio hasta el 31-dic, citas lunes a jueves 31)
import subprocess
subprocess.run(['python3','gen_esencial2_nicho_debito36_dic.py'],check=True)
s=open('esencial2_nicho_debito36_dic.html').read()
def rep(a,b):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b)
rep('su folio le respeta esta propuesta 30 días · sin pago ni compromiso','su folio le respeta esta propuesta hasta el 31 de diciembre · sin pago ni compromiso')
rep('Conozca Nogalar con su folio · <b>sáb 26 9:00–13:00 · 28–31 9:00–16:00</b> con cita','Conozca y firme en Nogalar con su folio · <b>lunes a jueves 31 · 9:00–16:00</b>, en el horario de su cita')
assert '30 días' not in s
open('esencial2_nicho_debito36_cierre.html','w').write(s)
