# 2 Esencial Pro + nicho 2 urnas sup de regalo (827291x2 + 827302) para HIJA que contrata para SUS PADRES. Base: esencial2_nicho_contrato_150_dic
import subprocess
subprocess.run(['python3','gen_esencial2_nicho_contrato_150_dic.py'],check=True)
s=open('esencial2_nicho_contrato_150_dic.html').read()
def R(a,b):
    global s
    assert a in s, a
    s=s.replace(a,b)
R('Previsión Familiar · Diciembre 2026','Previsión Familiar · Lunes 21 de diciembre')
R('<div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div>',
  '<div class="c">Plan para papá y mamá: <b>usted contrata, ellos quedan protegidos</b> · nicho para 2 urnas, Mausoleo Nogalar</div>')
R('<div><b>🛡️ Protección del titular</b>si falta antes de terminar, se condona su servicio y su espacio (25% pagado, 90 días)</div>',
  '<div><b>👨‍👩‍👧 Usted es la titular</b>sus papás quedan como usuarios: los designa sin costo y puede cambiarlos por escrito</div>')
a=s[s.index('<div class="cita">'):s.index('<div class="foot">')]
s=s.replace(a,'''<div class="cita"><div class="t">📅 Separe su cita con su correo electrónico</div><div class="s">Conozcan Nogalar en familia · L–V 9:00–16:00 · sáb 9:00–13:00 · precio 2026 hasta el 31</div>
 <div class="stp"><div><b class="n">1</b>Su <b>correo</b>: le separo día y hora</div><div><b class="n">2</b>Su <b>INE</b>: valida su folio y le recibimos en las instalaciones</div><div><b class="n">3</b><b>Sin pago ni compromiso</b> · precio respetado 30 días</div></div></div>
''')
open('esencial2_nicho_papas_hija_21dic.html','w').write(s)
