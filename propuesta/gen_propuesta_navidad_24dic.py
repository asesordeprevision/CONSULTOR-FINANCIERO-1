# Respuesta a leads FRÍA A2/B2 en Nochebuena/Navidad (24-25 dic): 2 Esencial + nicho de regalo, con Lucas 2:11
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_24dic.py'],check=True)
s=open('propuesta_nogalar_24dic.html').read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('Previsión Familiar · Jueves 24 de diciembre','Previsión Familiar · Navidad')
rep('⏳ QUEDAN 7 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳','🎄 NAVIDAD EN FAMILIA · PRECIOS 2026 HASTA EL JUEVES 31 🎄')
rep('<b>hoy 24 hasta 13:00 · sáb 26 9:00–13:00 · 28–31 9:00–16:00</b> con cita','<b>sáb 26 9:00–13:00 · 28–31 9:00–16:00</b> con cita')
verso=('<div class="nav"><div class="v">«Porque os ha nacido hoy, en la ciudad de David, un Salvador, que es Cristo el Señor.»</div>'
 '<div class="c">Lucas 2:11</div><div class="f">🎄 ¡Le deseo a usted y a su familia una muy Feliz Navidad! 🕊️</div></div>\n')
k=s.index('<div class="foot">'); s=s[:k]+verso+s[k:]
css=('.nav{background:linear-gradient(135deg,#7a1414,#a51c1c);border:3px solid #e6c66e;border-radius:14px;color:#fff;padding:7px 16px;text-align:center}'
 '.nav .v{font-size:16px;font-style:italic;line-height:1.3}.nav .c{font-size:13px;color:#ffe08a;margin-top:1px}'
 '.nav .f{font-size:19px;font-weight:bold;color:#ffe9a8;margin-top:3px}.g150{display:none}.wrap{gap:9px}\n</style>')
s=s.replace('</style>',css,1)
rep(' Uso del paquete: 50% / 75% / 100% pagado.','')
open('propuesta_navidad_24dic.html','w').write(s)
