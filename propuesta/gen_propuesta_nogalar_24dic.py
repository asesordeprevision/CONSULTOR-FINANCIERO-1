# Respuesta a leads del anuncio FRÍA A2/B2 (24-dic): 2 Esencial + nicho de regalo, número temporal 81 8113 0365
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_22dic_ceo.py'],check=True)
s=open('propuesta_nogalar_22dic_ceo.html').read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('Previsión Familiar · Martes 22 de diciembre','Previsión Familiar · Jueves 24 de diciembre')
rep('⏳ QUEDAN 9 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳','⏳ QUEDAN 7 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳')
rep('<b>L–V 9:00–16:00 · sáb 9:00–13:00</b> en el horario de su cita','<b>hoy 24 hasta 13:00 · sáb 26 9:00–13:00 · 28–31 9:00–16:00</b> con cita')
foot='<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 8113 0365</div></div>\n'
k=s.index('<div class="fine">'); s=s[:k]+foot+s[k:]
open('propuesta_nogalar_24dic.html','w').write(s)
