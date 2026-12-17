# Propuesta 3 categorías: servicio individual + paquete (2 Esencial / Universal 2+1 / Premier 2+1), Nogalar, jueves 17-dic. Solo cifras confirmadas.
import subprocess,re
subprocess.run(['python3','gen_3cat_preventa_16dic.py'],check=True)
s=open('nogalar_3cat_preventa_16dic.html').read()
def row(c,lbl,a,b,d):
    f=lambda v:'<td class="na">—</td>' if v=='—' else f'<td class="m">{v}</td>'
    return f'<tr class="{c}"><td>{lbl}</td>{f(a)}{f(b)}{f(d)}</tr>'
sec=lambda t:f'<tr class="sec"><td colspan="4">{t}</td></tr>'
T=('<table><tr><th>Opción</th><th>Esencial Pro</th><th>Universal Pro</th><th>Premier Pro</th></tr>'
 +sec('① SERVICIO INDIVIDUAL · 1 persona')
 +row('l','Precio de lista','$48,300 <small>(36 × $1,342.74)</small>','$62,300 <small>(36 × $1,731.94)</small>','$82,300 <small>(36 × $2,287.94)</small>')
 +row('s','💳 T. crédito 48 meses','—','—','48 × $1,494.44')
 +row('s','💳 T. crédito 36 meses','36 × $1,111.79','36 × $1,434.05','36 × $1,894.41')
 +row('','🏦 Débito 36 meses','36 × $1,172.21','—','36 × $1,997.37')
 +row('','📅 12 meses · enganche 15%','$5,234.51 + 11 × $2,697.52','$6,354.60 + 11 × $3,274.74','$8,394.60 + 11 × $4,326.02')
 +row('','💵 3 exhibiciones','—','3 × $13,289.34','—')
 +row('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$32,844 <small>(−32%)</small>','$39,872 <small>(−36%)</small>','$52,672 <small>(−36%)</small>')
 +sec('② PAQUETE · Esencial 2 servicios · Universal y Premier 2+1 (3 servicios, el 3º de regalo)')
 +row('l','Precio de lista','$96,600 <small>(2)</small>','$186,900 <small>(3)</small>','$246,900 <small>(3)</small>')
 +row('s','💳 T. crédito 48 meses','48 × $1,559.20','48 × $2,514.06','48 × $3,321.14')
 +row('s','💳 T. crédito 36 meses','36 × $1,976.51','36 × $3,186.93','36 × $4,210.02')
 +row('','📅 35 m · enganche 15% <small>(Esencial: débito)</small>','$9,853.20 + 35 × $1,596.22','$15,887.30 + 35 × $2,573.74','$20,987.55 + 35 × $3,399.98')
 +row('','📅 35 meses · enganche 20%','$13,137.60 + 35 × $1,497.69','$21,183.06 + 35 × $2,414.87','$27,983.40 + 35 × $3,190.11')
 +row('','💵 3 exhibiciones','3 × $20,605.94','3 × $33,225.01','3 × $43,891.14')
 +row('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$61,824 <small>(−36%)</small>','$99,685 <small>(−47%)</small>','$131,687 <small>(−47%)</small>')
 +row('l','Por persona de contado','$30,912','$33,228','$43,896')
 +'</table>')
s=re.sub(r'<table>.*?</table>',T,s,count=1,flags=re.S)
R=[('Previsión Familiar · Miércoles 16 de diciembre','Previsión Familiar · Jueves 17 de diciembre'),
 ('<div class="a">Preventa con precio 2026 · quedan 15 días</div>','<div class="a">Preventa con precio 2026 · quedan 14 días</div>'),
 ('2 servicios · <span>¡o el 3º de regalo!</span>','1 servicio · <span>o 2 + 1 de regalo</span>'),
 ('En Universal y Premier paga menos que 2 a lista y se lleva 3 · el 3º es 100% transferible','Elija categoría y plan: individual para 1 persona, o paquete con el 3º de regalo en Universal y Premier'),
 ('ESENCIAL PRO · 2</div>','ESENCIAL PRO · 1 o 2</div>'),
 ('UNIVERSAL PRO · 2+1</div>','UNIVERSAL PRO · 1 o 2+1</div>'),
 ('PREMIER PRO · 2+1 ★</div>','PREMIER PRO · 1 o 2+1 ★</div>'),
 ('⏳ Después del 31 de diciembre esta propuesta ya no se repite','💡 Por persona, el 2+1 sale más barato que el individual: Universal $33,228 vs $39,872 · Premier $43,896 vs $52,672 (contado)'),
 ('Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)','✈️ Con tarjeta de crédito: Certificado Vacacional Royal Holiday de obsequio · certificados limitados (reservación desde $3,999) · 📝 Anexo de beneficiarios en cada contrato'),
 ('claves 827291 ×2 / 827292 ×3 / 827294 ×3','claves 827291 / 827292 / 827294; servicio individual se usa al 100% pagado'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace('</style>','.tbl tr.sec td{background:#0f3d2e;color:#e8c766;font-weight:700;font-size:12px;text-align:left;padding:2px 6px}.tbl td small{font-size:10px}.cats .cat{font-size:12px}.cat .im img{height:38px}.hero .c{font-size:15px}</style>',1)
open('individual_2mas1_3cat_17dic.html','w').write(s)
