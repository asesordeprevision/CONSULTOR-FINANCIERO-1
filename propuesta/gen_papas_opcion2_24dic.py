# Respuesta a opción 2 "a mis papás" de la bienvenida del 81 8113 0365: 2 Esencial + nicho 2 urnas sup de regalo (827291 ×2 + 827302), titular neutro
import subprocess
subprocess.run(['python3','gen_esencial2_nicho_papas_hija_21dic.py'],check=True)
s=open('esencial2_nicho_papas_hija_21dic.html').read()
def R(a,b):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b)
R('Previsión Familiar · Lunes 21 de diciembre','Previsión Familiar · Diciembre 2026')
R('👨‍👩‍👧 Usted es la titular','👨‍👩‍👧 Usted es titular del plan')
R('Conozcan Nogalar en familia · L–V 9:00–16:00 · sáb 9:00–13:00 · precio 2026 hasta el 31','Conozcan Nogalar en familia · sáb 26 9:00–13:00 · 28 al 31 9:00–16:00 · o firme en línea · precio 2026 hasta el jueves 31')
R('WhatsApp 81 1627 6206','WhatsApp 81 8113 0365')
open('papas_opcion2_nogalar_24dic.html','w').write(s)
