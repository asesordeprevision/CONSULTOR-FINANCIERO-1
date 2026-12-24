# 2 Esencial + nicho 2 urnas sup de regalo, Nogalar: enfoque DÉBITO 36 meses sin enganche (827291 ×2 + 827302)
import subprocess
subprocess.run(['python3','gen_propuesta_nogalar_24dic.py'],check=True)
s=open('propuesta_nogalar_24dic.html').read()
def rep(a,b):
    global s
    assert a in s, a[:70]
    s=s.replace(a,b)
rep('Previsión Familiar · Jueves 24 de diciembre','Previsión Familiar · Diciembre 2026')
rep('⏳ QUEDAN 7 DÍAS · PRECIOS 2026 HASTA EL JUEVES 31 ⏳','⏳ PRECIOS 2026 HASTA EL JUEVES 31 DE DICIEMBRE ⏳')
rep('<div class="b" style="font-size:42px">2 Esencial Pro + <span>¡nicho de regalo!</span></div><div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div>',
    '<div class="b" style="font-size:42px">2 Esencial Pro + <span>¡nicho de regalo!</span></div><div class="c">Con su tarjeta de DÉBITO · 36 meses sin enganche · nicho 2 urnas, piso 5 nivel superior</div>')
a=s.index('<div class="tbl">'); b=s.index('<div class="kh">')
new='''<div class="tbl"><div class="h">SU PLAN CON TARJETA DE DÉBITO · DESDE PRECIO DE LISTA</div><table><tr><th>Concepto</th><th>Usted paga</th><th>Detalle</th><th>Ahorro</th></tr>
<tr class="l"><td>Precio de lista (2 Esencial $96,600 + nicho $32,000)</td><td class="m"><s>$128,600</s></td><td><s>36 × $3,575.08</s></td><td class="a">—</td></tr>
<tr class="s"><td>🏦 Débito 36 meses · SIN enganche <span class="tg">SU PLAN</span></td><td class="m" style="font-size:26px">36 × $2,427.48</td><td>precio $87,319.40 · <b>$1,147.60 menos cada mes</b> que la de lista</td><td class="a">$41,281 (32%)</td></tr>
<tr><td>✅ Al firmar solo se carga</td><td class="m">$2,427.48</td><td>la 1ª mensualidad · luego 35 iguales, domiciliadas</td><td class="a">—</td></tr>
<tr><td>☀️ Equivale a</td><td class="m">&lt; $81 diarios</td><td>por los 2 servicios y el nicho, todo incluido</td><td class="a">—</td></tr>
<tr><td>📊 Uso del 1º / 2º servicio</td><td class="m">pago 18 / 27</td><td>todo al pago 36 · antes, solo cubre la diferencia</td><td class="a">—</td></tr>
<tr><td>🛡️ Protección del titular</td><td class="m">desde el pago 9</td><td>+ 90 días de la firma (titular de 18 a 60 años)</td><td class="a">—</td></tr>
</table></div>
<div class="hl"><div class="t">🎁 Los 2 servicios a lista cuestan $96,600: con débito paga $87,319 por TODO · ¡el nicho le sale de regalo!</div><div class="s" style="font-size:14px">💳 ¿Tiene tarjeta de crédito? A 36 meses paga <b>$2,302.35</b> ($125 menos al mes) y además lleva el <b>Certificado Vacacional Royal Holiday</b> de obsequio · <b>certificados limitados</b></div></div>
'''
s=s[:a]+new+s[b:]
rep('Certificado vacacional: titular del contrato, sujeto a disponibilidad y a las condiciones de Royal Holiday.','Certificado vacacional solo con tarjeta de crédito: titular del contrato, sujeto a disponibilidad y a las condiciones de Royal Holiday.')
rep('<b>hoy 24 hasta 13:00 · sáb 26 9:00–13:00 · 28–31 9:00–16:00</b> con cita','<b>sáb 26 9:00–13:00 · 28–31 9:00–16:00</b> con cita')
open('esencial2_nicho_debito36_dic.html','w').write(s)
