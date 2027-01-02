# 5 anuncios Capillas Marianas (SaleADSia), enero 2027, SIN precios hasta tener capturas GCM8/MC26.
import subprocess, os
D=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(D,'marianas_ene')
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:"DejaVu Sans",Arial,sans-serif;overflow:hidden;background:#0c2614;color:#fff;position:relative}
.bg{position:absolute;left:0;right:0;top:0;height:1010px;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25) 0%,rgba(0,0,0,0) 14%,rgba(12,38,20,0) 42%,rgba(12,38,20,.88) 60%,#0c2614 72%)}
.logo{position:absolute;top:32px;left:36px;background:#fff;border-radius:14px;padding:6px 10px;box-shadow:0 4px 14px rgba(0,0,0,.35)}.logo img{height:92px;display:block}
.tag{position:absolute;top:46px;right:36px;background:#0c2614;border:3px solid #e6c66e;color:#ffd76a;border-radius:30px;padding:10px 22px;font-weight:bold;font-size:22px;letter-spacing:1px}
.ph{position:absolute;top:158px;right:36px;background:rgba(0,0,0,.55);border-radius:10px;padding:6px 14px;font-size:17px;font-weight:bold}
.box{position:absolute;left:44px;right:44px;bottom:168px}
.k{font-size:22px;letter-spacing:3px;color:#e6c66e;font-weight:bold;margin-bottom:12px}
h1{font-size:62px;line-height:1.08;font-weight:900;text-shadow:0 3px 14px rgba(0,0,0,.6)}
h1 span{color:#ffd76a}
.sub{font-size:27px;line-height:1.38;margin-top:16px;color:#eef3ee}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.chips div{background:rgba(255,255,255,.1);border:2px solid rgba(230,198,110,.75);border-radius:30px;padding:9px 17px;font-size:20px;font-weight:bold}
.cta{position:absolute;left:44px;right:44px;bottom:66px;background:#25a244;border-radius:40px;text-align:center;font-size:31px;font-weight:bold;padding:19px;box-shadow:0 6px 20px rgba(0,0,0,.4)}
.fine{position:absolute;left:44px;right:44px;bottom:16px;font-size:14px;line-height:1.35;color:rgba(255,255,255,.72);text-align:center}'''
FINE='Grupo Gayosso · Capillas Marianas, Av. Lázaro Cárdenas 1005 Pte., Col. Loma Larga, San Pedro Garza García, N.L. Fotografías reales de las instalaciones. Condiciones vigentes en enero de 2027, sujetas a disponibilidad.'
ADS=[
 ('1_prestigio','fachada_noche.jpg','center 40%','Capillas Marianas · San Pedro',610,'GRUPO GAYOSSO · DESDE 1875',
  'Lo que su familia <span>ya conoce</span>, ahora planeado por usted','Capillas Marianas, en San Pedro: la casa funeraria Gayosso de Monterrey. Decida hoy el lugar y la forma, con calma.',
  ['🕊️ Inhumación o cremación','🔒 Precio congelado','📅 Condiciones de enero']),
 ('2_sala_premier','sala_premier_60_frontal.jpg','center 55%','Sala de velación Premier',560,'PREMIER PRO · SALA PARA 60 PERSONAS',
  'El lugar donde su familia <span>se reunirá</span>, elegido por usted','Salas Premier y Magna (5º piso), Lourdes y Fátima (4º piso), 24 horas. Premier Pro: lujo completo y red de 24 agencias Gayosso en México.',
  ['👨‍👩‍👧 60 personas sentadas','🌐 Red de 24 agencias','🕊️ Inhumación o cremación']),
 ('3_con_ellos','lobby_jardin_interior_recorte.jpg','center 50%','Salas de estar y jardín interior',600,'PLANES FAMILIARES · UNIVERSAL Y PREMIER',
  'Papá, mamá y usted: <span>con ellos</span>, no por ellos','Decídanlo juntos ahora, para que nadie tenga que decidir solo el día más difícil. Un solo plan, mensualidades fijas y sin intereses.',
  ['👨‍👩‍👦 Para toda la familia','💳 Sin enganche requerido','🔒 Precio congelado']),
 ('4_nichos','capilla_ecumenica_nichos_premier.jpg','center 45%','Capilla ecuménica y nichos',600,'MAUSOLEO CAPILLAS MARIANAS',
  'Un lugar <span>a perpetuidad</span> para su familia, en San Pedro','Nichos junto a la capilla ecuménica, con vista a la Sierra Madre. Un lugar de reunión para las próximas generaciones.',
  ['♾️ Uso a perpetuidad','⛪ Capilla ecuménica','👪 Nichos de 2 a 6 urnas']),
 ('5_recorrido','lobby_salas_estar_recepcion.jpg','center 50%','Recepción y salas de estar',590,'RECORRIDO GUIADO · CON CITA',
  '¿Universal o Premier? <span>Elíjalo en su recorrido</span>','Conozca salas, capilla y nichos antes de decidir. Le explico qué incluye, qué no y cada opción de pago, desde el precio de lista.',
  ['🗓️ Recorrido con cita','✅ Asesor oficial Gayosso','📅 Condiciones de enero']),
]
for n,foto,pos,lab,top,k,h,s,ch in ADS:
  html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('__TOP__',str(top))}</style></head><body>
<div class="bg" style="background-image:url(../fotos_marianas/{foto});background-position:{pos}"></div><div class="sh"></div>
<div class="logo"><img src="../logo_150_gayosso.jpg"></div><div class="tag">CONDICIONES DE ENERO 2027</div><div class="ph">📷 {lab}</div>
<div class="box"><div class="k">{k}</div><h1>{h}</h1><div class="sub">{s}</div><div class="chips">{''.join(f'<div>{c}</div>' for c in ch)}</div></div>
<div class="cta">💬 Escríbame por WhatsApp · 81 1627 6206</div><div class="fine">{FINE}</div></body></html>'''
  p=os.path.join(O,f'marianas_{n}.html'); open(p,'w').write(html)
  subprocess.run(['node',os.path.join(D,'render.js'),p,p[:-5]+'.png'],check=True)
  subprocess.run(['python3','-c',f"from PIL import Image;Image.open('{p[:-5]}.png').convert('RGB').save('{p[:-5]}.jpg',quality=92)"],check=True)
print('ok')
