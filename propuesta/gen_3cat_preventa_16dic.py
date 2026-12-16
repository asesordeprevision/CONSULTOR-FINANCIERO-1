# Oferta de preventa 3 categorías (2 Esencial / Universal 2+1 / Premier 2+1) con enganches confirmados 15-dic, Nogalar, miércoles 16-dic
import subprocess
subprocess.run(['python3','gen_2serv_2mas1_urgencia_14dic.py'],check=True)
s=open('nogalar_2serv_2mas1_urgencia_14dic.html').read()
R=[('Previsión Familiar · Lunes 14 de diciembre','Previsión Familiar · Miércoles 16 de diciembre'),
 ('<td>📅 35 meses · enganche 20%</td><td class="m">$13,137.60 + 35 × $1,497.69</td><td class="na">—</td><td class="na">—</td>',
  '<td>📅 35 meses · enganche 20%</td><td class="m">$13,137.60 + 35 × $1,497.69</td><td class="m">$21,183.06 + 35 × $2,414.87</td><td class="m">$27,983.40 + 35 × $3,190.11</td>'),
 ('<td>🏦 Débito 35 m · enganche 15%</td><td class="m">$9,853.20 + 35 × $1,596.22</td><td class="na">—</td><td class="na">—</td>',
  '<td>📅 35 meses · enganche 15%</td><td class="m">$9,853.20 + 35 × $1,596.22</td><td class="m">$15,887.30 + 35 × $2,573.74</td><td class="m">$20,987.55 + 35 × $3,399.98</td>'),
 ('<td class="m">3 × $33,225.01</td><td class="na">—</td>','<td class="m">3 × $33,225.01</td><td class="m">3 × $43,891.14</td>'),
 ('<div class="a">Quedan pocos días de preventa con precio 2026</div>','<div class="a">Preventa con precio 2026 · quedan 15 días</div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace('</style>','.cat .im img{height:52px}.tbl td,.tbl th{padding:1px 6px}.tbl td.m{font-size:14px}.tbl table{font-size:12.5px}.hero .b{font-size:34px!important}.fine{font-size:10px}</style>',1)
s=s.replace('<td>📅 35 meses · enganche 15%</td>','<td>📅 35 meses · enganche 15% <small>(Esencial: débito)</small></td>')
open('nogalar_3cat_preventa_16dic.html','w').write(s)
