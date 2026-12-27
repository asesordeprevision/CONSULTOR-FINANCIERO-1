# Propuesta SIN FECHA para leads hasta el 31-dic: 2 Esencial + nicho 2 urnas sup de regalo (827291 x2 + 827302),
# cierre desde el inicio, folio hasta el 31-dic, cita con correo primero e INE después, WhatsApp temporal 81 8113 0365.
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_22dic_ceo.py'],check=True)
s=open('propuesta_nogalar_22dic_ceo.html').read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('Previsión Familiar · Martes 22 de diciembre','Previsión Familiar · Diciembre 2026')
rep('⏳ QUEDAN 9 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · sin pago ni compromiso</small>',
    '⏳ ÚLTIMOS DÍAS · PRECIOS 2026 SOLO HASTA EL JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta hasta el 31 de diciembre · sin pago ni compromiso</small>')
rep('<b>L–V 9:00–16:00 · sáb 9:00–13:00</b> en el horario de su cita','<b>lunes a jueves 31 · 9:00–16:00</b> en el horario de su cita')
rep('📅 Separe hoy su cita con su correo electrónico','📅 Elija su opción y separe hoy su cita con su correo')
foot='<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 8113 0365</div></div>\n'
k=s.index('<div class="fine">'); s=s[:k]+foot+s[k:]
open('propuesta_cierre_dic.html','w').write(s)
