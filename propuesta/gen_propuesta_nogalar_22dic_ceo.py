# Propuesta del día 22-dic, versión CEO: 2 Esencial + nicho de regalo (827291 x2 + 827302) con cierre a cita y doble camino (en línea / presencial)
import subprocess,re
subprocess.run(['python3','gen_esencial2_nicho_contrato_150_dic.py'],check=True)
s=open('esencial2_nicho_contrato_150_dic.html').read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('Previsión Familiar · Diciembre 2026','Previsión Familiar · Martes 22 de diciembre')
rep('🎁 PREVENTA · PRECIOS 2026 HASTA EL 31 DE DICIEMBRE 🎁<small>Folios limitados · su folio le respeta esta propuesta 30 días · cita presencial sin compromiso</small>',
    '⏳ QUEDAN 9 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · sin pago ni compromiso</small>')
i=s.index('<div class="cita">'); j=s.index('<div class="fine">')
cita='''<div class="cita"><div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · elija cómo contratar</div>
 <div class="stp"><div><b class="n">💻 En línea</b>Recibe el correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular en menos de 5 minutos</div><div><b class="n">🏛️ Presencial</b>Conozca Nogalar con su folio · <b>L–V 9:00–16:00 · sáb 9:00–13:00</b> en el horario de su cita</div><div><b class="n">✅ Al firmar</b>Solo se carga el primer pago · <b>5 días hábiles</b> para cancelar con devolución</div></div></div>
'''
s=s[:i]+cita+s[j:]
open('propuesta_nogalar_22dic_ceo.html','w').write(s)
