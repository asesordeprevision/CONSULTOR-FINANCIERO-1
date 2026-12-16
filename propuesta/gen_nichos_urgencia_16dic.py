# Nichos Mausoleo Nogalar con urgencia de preventa (precio 2026 hasta el 31-dic) y folio; formato "150 años"
import subprocess
subprocess.run(['python3','gen_nichos_catalogo_150_dic.py'],check=True)
s=open('nichos_catalogo_150_nogalar_dic.html').read()
R=[('Previsión Familiar · Diciembre 2026','Previsión Familiar · Miércoles 16 de diciembre'),
 ('★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precio de preventa · su folio le respeta esta propuesta 30 días · lugares limitados</small>',
  '⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · los mejores niveles se apartan primero · en enero aplica precio nuevo</small>'),
 ('<div class="b" style="font-size:38px">Nichos · <span>Mausoleo Nogalar</span></div>',
  '<div class="a">Quedan pocos días de preventa</div><div class="b" style="font-size:38px">Nichos · <span>Mausoleo Nogalar</span></div>'),
 ('<div class="t">🎁 ¿Son 2 personas? 2 Esencial Pro + nicho 2 urnas de regalo</div>',
  '<div class="t">⏳ El nicho que aparte hoy con folio ya no se ofrece a nadie más</div>'),
 ('<div class="t">📅 Aparte hoy su folio de preventa</div><div class="s">Av. Nogalar Sur 420 A, San Nicolás · visitas solo con folio y en el horario de su cita</div>',
  '<div class="t">📅 Aparte HOY su nicho con folio · quedan pocos</div><div class="s">Conózcalo sin compromiso con su folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita · Av. Nogalar Sur 420 A</div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace('<div class="s">Desde <b>$1,816.24 al mes</b>','<div class="s">🎁 ¿Son 2 personas? 2 Esencial Pro + nicho 2 urnas de regalo desde <b>$1,816.24 al mes</b>')
open('nichos_urgencia_150_nogalar_16dic.html','w').write(s)
