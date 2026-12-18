# Propuesta para matrimonios que preguntan por 2 servicios: 2 Esencial vs Universal 2+1 vs Premier 2+1, Nogalar, viernes 18-dic
import subprocess
subprocess.run(['python3','gen_3cat_preventa_16dic.py'],check=True)
s=open('nogalar_3cat_preventa_16dic.html').read()
R=[('Previsión Familiar · Miércoles 16 de diciembre','Previsión Familiar · Viernes 18 de diciembre'),
 ('<div class="a">Preventa con precio 2026 · quedan 15 días</div>','<div class="a">Para usted y su pareja · precio 2026 hasta el 31 de diciembre</div>'),
 ('2 servicios · <span>¡o el 3º de regalo!</span>','Los 2 protegidos · <span>¡o 3 por menos!</span>'),
 ('En Universal y Premier paga menos que 2 a lista y se lleva 3 · el 3º es 100% transferible',
  'En Universal y Premier paga menos que 2 a lista y se lleva 3: el 3º queda para papá, mamá o un hijo'),
 ('Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)',
  '✈️ Con T. de crédito: Certificado Vacacional Royal Holiday · <b>certificados limitados</b> (reservación desde $3,999) · 📝 Anexo de beneficiarios en cada contrato'),
  ('Multiplaza:</b> agencias de su categoría o inferior','Multiplaza:</b> red de 24 agencias Gayosso en México'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nogalar_matrimonio_2serv_3cat_18dic.html','w').write(s)
