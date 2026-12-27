# 1 Esencial Pro + nicho chico 2 urnas SUP Nogalar (827291 + 827302), version de cierre sin fecha (hasta 31-dic).
import subprocess
subprocess.run(['python3','gen_esencial1_nicho_sup_150_dic.py'],check=True)
s=open('esencial1_nicho_sup_150_nogalar_dic.html').read()
R=[('Previsión Familiar · Sábado 12 de diciembre de 2026','Previsión Familiar · Diciembre 2026'),
 ('★ PREVENTA · NUEVA CASA FUNERARIA GAYOSSO EN SAN NICOLÁS ★<small>Precios 2026 · su folio le respeta esta propuesta 30 días · lugares limitados</small>',
  '⏳ ÚLTIMOS DÍAS · PRECIOS 2026 SOLO HASTA EL JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta hasta el 31 de diciembre</small>'),
 ('Beneficio de preventa con tarjeta de crédito: Certificado Vacacional Royal Holiday','Beneficio de preventa con tarjeta de crédito · certificados limitados: Certificado Vacacional Royal Holiday'),
 ('<div class="t">📅 Aparte hoy su folio a precio de preventa</div><div class="s">Conozca Nogalar con su folio apartado y en el horario de su cita</div>',
  '<div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · visitas lunes a jueves 31 · 9:00–16:00 en el horario de su cita, o firma en línea</div>'),
 ('<b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b>','<b class="n">1</b>Correo para su cita, luego INE · <b>sin pago ni compromiso</b>'),
 ('Le respeta precio de preventa <b>30 días</b>','Le respeta la propuesta <b>hasta el 31 de diciembre</b>'),
 ('WhatsApp 81 1627 6206','WhatsApp 81 8113 0365'),
 ('Firma desde su celular · solo se carga el primer pago','Firma presencial en Nogalar o en línea desde su celular · solo se carga el primer pago'),
 ('Uso del paquete: 50% / 75% / 100% pagado.','Uso del paquete: 50% / 75% / 100% pagado. Cada contrato incluye su Anexo de Beneficiarios.')]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
assert '30 días' not in s
open('esencial1_nicho_sup_cierre_dic.html','w').write(s)
