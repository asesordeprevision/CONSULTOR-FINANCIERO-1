# Nichos Mausoleo Nogalar 17-dic: respuesta a "¿el nicho es solo por unos años? ¿hay que volver a pagar?" (perpetuidad, contrato PROFECO 3692-2022)
import subprocess
subprocess.run(['python3','gen_nichos_urgencia_16dic.py'],check=True)
s=open('nichos_urgencia_150_nogalar_16dic.html').read()
R=[('Previsión Familiar · Miércoles 16 de diciembre','Previsión Familiar · Jueves 17 de diciembre'),
 ('<div class="t">⏳ El nicho que aparte hoy con folio ya no se ofrece a nadie más</div><div class="s">🎁 ¿Son 2 personas? 2 Esencial Pro + nicho 2 urnas de regalo desde <b>$1,816.24 al mes</b> (T. crédito 48 m) o <b>$72,016</b> de contado: paga menos que los 2 servicios a lista ($96,600)</div>',
  '<div class="t">♾️ Su nicho es A PERPETUIDAD: se paga una sola vez, no se renta por años</div><div class="s">Al liquidar recibe su <b>Título de Derecho de Uso a Perpetuidad</b> (contrato PROFECO 3692-2022) · solo hay cuota anual de mantenimiento y conservación · 📝 Anexo de beneficiarios en cada contrato · ✈️ Certificado vacacional con T. de crédito · <b>certificados limitados</b></div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('nichos_perpetuidad_150_nogalar_17dic.html','w').write(s)
