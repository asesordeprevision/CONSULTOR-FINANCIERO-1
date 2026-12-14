# Urgencia de preventa: 2 Esencial (todos los planes) vs Universal/Premier 2+1, Nogalar, formato "150 años"
import subprocess
subprocess.run(['python3','gen_2serv_2mas1_3cat_150_dic.py'],check=True)
s=open('nogalar_2serv_2mas1_3cat_150_dic.html').read()
R=[('Previsión Familiar · Diciembre 2026','Previsión Familiar · Lunes 14 de diciembre'),
 ('★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small>',
  '⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · Nueva casa funeraria Gayosso en San Nicolás · en enero aplica precio nuevo</small>'),
 ('<div class="a">Usted necesita proteger a 2 personas</div>','<div class="a">Quedan pocos días de preventa con precio 2026</div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
# filas extra de Esencial (se insertan en la tabla ya renderizada)
fila=lambda t,v:f'<tr class=""><td>{t}</td><td class="m">{v}</td><td class="na">—</td><td class="na">—</td></tr>'
k='<tr class=""><td>📅 12 meses · enganche 15%</td>'
assert k in s
s=s.replace(k,fila('📅 35 meses · enganche 20%','$13,137.60 + 35 × $1,497.69')+fila('📅 24 meses · enganche 15%','$9,853.20 + 23 × $2,423.89')+k)
old='<div class="hl"><div class="t">🎁 ¿Solo necesita 2? El 3º de regalo queda para otro familiar</div>'
assert old in s
s=s.replace(old,'<div class="hl"><div class="t">⏳ Después del 31 de diciembre esta propuesta ya no se repite</div>')
s=s.replace('<div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>',
 '<div class="t">📅 Aparte HOY su folio · quedan pocos</div><div class="s">Visita sin compromiso con folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita</div>')
s=s.replace('Usted decide después quién lo usa, sin costo','🎁 El 3º de regalo es 100% transferible: usted decide quién lo usa, sin costo')
open('nogalar_2serv_2mas1_urgencia_14dic.html','w').write(s)
