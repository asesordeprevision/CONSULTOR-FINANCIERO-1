# Propuesta 3 personas (titular, esposo e hija): 3 Esencial vs Universal/Premier 2+1, Nogalar, formato "150 años"
import subprocess
subprocess.run(['python3','gen_3serv_folio_urgencia_15dic.py'],check=True)
s=open('nogalar_3serv_folio_urgencia_15dic.html').read()
R=[('Previsión Familiar · Martes 15 de diciembre','Previsión Familiar · Jueves 17 de diciembre'),
 ('<div class="a">Folio apartado para 3 personas · quedan pocos</div>','<div class="a">Para usted, su esposo y su hija</div>'),
 ('3 servicios · <span>¡compare las 3 categorías!</span>','3 servicios · <span>¡su familia protegida!</span>'),
('Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)</div>',
  '✈️ Con T. de crédito: Certificado Vacacional Royal Holiday · <b>certificados limitados</b> (reservación desde $3,999) · 📝 Anexo de beneficiarios en cada contrato</div>'),
('<td class="m">$19,706.40 + 35 × $2,246.53</td><td class="na">—</td><td class="na">—</td>',
  '<td class="m">$19,706.40 + 35 × $2,246.53</td><td class="m">$21,183.06 + 35 × $2,414.87</td><td class="m">$27,983.40 + 35 × $3,190.11</td>'),
 ('<td class="m">3 × $33,225.01</td><td class="na">—</td>','<td class="m">3 × $33,225.01</td><td class="m">3 × $43,891.14</td>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nogalar_3personas_familia_17dic.html','w').write(s)
