# 3 muestras para el post del jueves 10-dic: "no hay edad para la previsión" (1080x1350)
src = open('../carrusel_dic/gen.py').read().split('slides = []')[0]
exec(src)
L = '../carrusel_dic/'
BAND = BAND.replace('src="logo_g_blanco.png"', f'src="{L}logo_g_blanco.png"')
BAND_SIN = BAND.replace('Preventa<br>Nogalar', 'Previsión<br>Familiar')
PF = f'<img class="logo" style="width:240px" src="{L}logo_pf_blanco.png">'
EXTRA = """.q{font-size:44px;line-height:1.35;margin-top:36px;text-shadow:0 2px 10px rgba(0,0,0,.6)}
.age{display:flex;gap:26px;align-items:flex-start;background:rgba(20,26,18,.62);border-left:6px solid #C9A45C;border-radius:14px;padding:22px 28px;margin-top:22px}
.age .e{font-size:46px;font-weight:800;color:#f3d27a;min-width:210px;white-space:nowrap;line-height:1.1}
.age p{font-size:31px;line-height:1.35;margin:0}"""
M = {}
M['A'] = ('fachada_jardineras.jpg', 5, f"""{PF}<h1>¿“Muy joven” para pensar en <b>previsión?</b></h1>
<h2>Justo por eso conviene hoy:</h2>
<div class="list">
<div><b>Precio congelado:</b> lo que contrata hoy no sube después.</div>
<div><b>Mensualidades más cómodas</b> al repartirlas con calma.</div>
<div><b>Protección del titular:</b> solo si firma entre los 18 y 60 años.</div>
<div><b>Y puede proteger a sus papás:</b> usted contrata, ellos lo usan.</div></div>""")
M['B'] = ('olivo_duela.jpg', 4, f"""{PF}<h1>No hay edad para <b>prever</b></h1>
<h2>Hay buenas razones en cada etapa:</h2>
<div class="age"><div class="e">25 a 40</div><p>Congela el precio y protege a sus papás con una mensualidad cómoda.</p></div>
<div class="age"><div class="e">40 a 60</div><p>Deja todo en orden para su pareja e hijos, con la protección del titular.</p></div>
<div class="age"><div class="e">60 +</div><p>Decide usted cómo quiere su servicio, sin cargar a nadie.</p></div>""")
M['C'] = ('sala_amplia_sillones.jpg', 7, f"""{PF}<h1>¿Sus papás ya tienen su <b>plan funerario?</b></h1>
<p class="q">Usted puede <b style="color:#f3d27a">contratarlo por ellos</b>.</p>
<div class="box"><p><b>Usted contrata, ellos lo usan.</b> El plan es 100% transferible: usted decide qué familiar usa cada servicio.</p></div>
<div class="box"><p>Precio congelado y sin intereses pagando a tiempo.</p></div>
<div class="btn">💬 Pregúnteme cómo</div>""")
for k, (foto, blur, body) in M.items():
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body>
<div class="bg" style="background-image:url('{F}{foto}');--b:{blur}px;background-position:center"></div><div class="sh"></div>
<div class="c">{body}</div>{BAND_SIN}</body></html>"""
    open(f'muestra_{k}.html', 'w').write(html)
