# Nichos Mausoleo Nogalar 22-dic: preventa detallada nivel CEO (catálogo completo + perpetuidad), cita con correo y después INE; horario especial 24-dic
import subprocess
subprocess.run(['python3','gen_nichos_solo_18dic.py'],check=True)
s=open('nichos_solo_150_nogalar_18dic.html').read()
R=[('Previsión Familiar · Viernes 18 de diciembre','Previsión Familiar · Martes 22 de diciembre'),
 ('<div class="a">Sí, nicho solo para cenizas · quedan 13 días de preventa</div>','<div class="a">Preventa de nichos · quedan 9 días · hasta el jueves 31</div>'),
 ('⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳','⏳ QUEDAN 9 DÍAS · PRECIO DE PREVENTA 2026 HASTA EL JUEVES 31 ⏳'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
i=s.index('<div class="cita">'); j=s.index('<div class="foot">')
cita='''<div class="cita"><div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · el nivel y la ubicación que elija ya no se ofrecen a nadie más</div>
 <div class="stp"><div><b class="n">🏛️ Conózcalo</b>Mié 23 9:00–16:00 · <b>jue 24 9:00–13:00</b> · sáb 26 9:00–13:00, con folio y cita</div><div><b class="n">💻 O en línea</b>Correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular</div><div><b class="n">✅ Sin riesgo</b>Folio sin pago · respeta precio <b>30 días</b> · 5 días hábiles para cancelar</div></div></div>
'''
s=s[:i]+cita+s[j:]
open('nichos_preventa_150_nogalar_22dic.html','w').write(s)
