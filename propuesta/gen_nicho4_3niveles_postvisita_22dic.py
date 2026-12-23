# Versión post-visita del nicho 4 urnas 3 niveles: el cliente ya conoció el mausoleo; el cierre pide folio.
import re
s=open('nicho4_3niveles_150_nogalar_22dic.html',encoding='utf-8').read()
a=s.index('<div class="cita">'); b=s.index('<div class="foot">') if '<div class="foot">' in s else None
old=s[a:b]
new='''<div class="cita"><div class="t">✅ Gracias por su visita · ya conoció su lugar: apártelo hoy</div><div class="s">Su folio le aparta el nivel que eligió y el precio 2026 por 30 días · sin pago ni compromiso · el nicho que usted aparte ya no se ofrece a nadie más</div>
 <div class="stp"><div><b class="n">1 · Correo</b>Con su correo genero su folio a su nombre</div><div><b class="n">2 · INE</b>Para validar el folio y la ubicación elegida</div><div><b class="n">3 · Firma</b>En línea desde su celular (correo <b>"Asegura hoy la paz del mañana"</b>) o en oficina · <b>último día jueves 31</b></div></div></div>
'''
s=s.replace(old,new)
s=s.replace('· usted elige el lugar</div>','· el lugar que usted eligió</div>',1)
open('nicho4_3niveles_postvisita_22dic.html','w',encoding='utf-8').write(s)
