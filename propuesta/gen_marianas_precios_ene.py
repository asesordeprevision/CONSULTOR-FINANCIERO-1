# 3 anuncios Capillas Marianas CON PRECIO (enero 2027), capturas GCM8: Universal 2+1 (826885) y Premier 2+1 (826890).
import subprocess, os, re
D=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(D,'marianas_ene')
src=open(os.path.join(D,'gen_marianas_saleadsia_ene.py')).read()
CSS=re.search(r"CSS='''(.*?)'''",src,re.S).group(1)
CSS=CSS.replace('bottom:168px','bottom:150px').replace('font-size:62px','font-size:56px')
CSS=CSS.replace('bottom:66px','bottom:84px').replace('bottom:150px','bottom:166px').replace('font-size:14px;line-height:1.35','font-size:13px;line-height:1.3')
CSS+='''
.pr{display:flex;gap:14px;margin-top:20px}
.pr>div{flex:1;background:#fff;color:#0c2614;border-radius:18px;padding:14px 16px;text-align:center;border:4px solid #e6c66e}
.pr b{display:block;font-size:19px;letter-spacing:1px;color:#2d6a3e}
.pr .n{font-size:50px;font-weight:900;line-height:1.05}
.pr .n small{font-size:19px;font-weight:bold}
.pr i{display:block;font-style:normal;font-size:16px;color:#444;margin-top:4px}
.gift{margin-top:14px;background:rgba(230,198,110,.16);border:2px dashed #e6c66e;border-radius:14px;padding:10px 14px;font-size:19px;line-height:1.35}
.gift b{color:#ffd76a}'''
GIFT='🎁 <b>Certificado vacacional de obsequio</b> (Royal Holiday, tarifa regular $24,995; reservación desde $3,999) con tarjeta de crédito · <b>Folios limitados · aplican restricciones</b>'
BASE='Grupo Gayosso · Capillas Marianas, Av. Lázaro Cárdenas 1005 Pte., San Pedro Garza García, N.L. Promoción 3 servicios + 33.33% de descuento, vigente al 31-ene-2027. '
ADS=[
 ('6_premier_precio','sala_premier_60_frontal.jpg','center 55%','Sala de velación Premier','PREMIER PRO · 3 SERVICIOS, PAGA 2',
  'Sala Premier para <span>60 personas</span>, con el 3er servicio de obsequio','Lujo completo, red de 24 agencias Gayosso en México, inhumación o cremación.',
  [('PREMIER PRO','$1,153','por servicio al mes','48 × $3,460.36 los 3 servicios')],
  'Precio de lista 3 Premier Pro: $257,250.00 (36 × $7,151.55). Promoción D048 con tarjeta de crédito: 48 × $3,460.36, total $166,363.32 (ahorro 35.33% vs lista).'),
 ('7_universal_precio','lobby_jardin_interior_recorte.jpg','center 50%','Salas de estar y jardín interior','UNIVERSAL PRO · 3 SERVICIOS, PAGA 2',
  'Papá, mamá y usted: <span>3 servicios</span> por menos de lo que cuestan 2','Un solo plan familiar en Capillas Marianas, precio congelado y sin intereses.',
  [('UNIVERSAL PRO','$873','por servicio al mes','48 × $2,618.98 los 3 servicios')],
  'Precio de lista 3 Universal Pro: $194,700.03 (36 × $5,412.66). Promoción D048 con tarjeta de crédito: 48 × $2,618.98, total $125,912.32 (ahorro 35.33% vs lista).'),
 ('8_universal_o_premier','lobby_salas_estar_recepcion.jpg','center 50%','Recepción y salas de estar','PLAN FAMILIAR · 3 SERVICIOS, PAGA 2',
  '¿Universal o Premier? <span>Elíjalo en su recorrido</span>','Conozca salas, capilla y nichos antes de decidir, con cita.',
  [('UNIVERSAL PRO','$873','por servicio al mes','48 × $2,618.98 (3 servicios)'),('PREMIER PRO','$1,153','por servicio al mes','48 × $3,460.36 (3 servicios)')],
  'Lista 3 Universal Pro $194,700.03 / 3 Premier Pro $257,250.00. Promoción D048 con tarjeta de crédito; ahorro 35.33% vs lista; mayor ahorro de contado.'),
]
for n,foto,pos,lab,k,h,s,prs,fine in ADS:
  pr=''.join(f'<div><b>{a}</b><span class="n">{b}<small> {c}</small></span><i>{d}</i></div>' for a,b,c,d in prs)
  pr=pr.replace('<span class="n">','<div class="n">').replace('</small></span>','</small></div>')
  html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url(../fotos_marianas/{foto});background-position:{pos}"></div><div class="sh"></div>
<div class="logo"><img src="../logo_150_gayosso.jpg"></div><div class="tag">CONDICIONES DE ENERO 2027</div><div class="ph">📷 {lab}</div>
<div class="box"><div class="k">{k}</div><h1>{h}</h1><div class="sub">{s}</div><div class="pr">{pr}</div><div class="gift">{GIFT}</div></div>
<div class="cta">💬 Escríbame por WhatsApp · 81 1627 6206</div><div class="fine">{BASE}{fine}</div></body></html>'''
  p=os.path.join(O,f'marianas_{n}.html'); open(p,'w').write(html)
  subprocess.run(['node',os.path.join(D,'render.js'),p,p[:-5]+'.png'],check=True)
  subprocess.run(['python3','-c',f"from PIL import Image;Image.open('{p[:-5]}.png').convert('RGB').save('{p[:-5]}.jpg',quality=92)"],check=True)
print('ok')
