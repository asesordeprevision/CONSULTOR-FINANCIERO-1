# 3 muestras de post de reconocimientos (oct 3er lugar / nov 1er lugar), 1080x1350. Cifras de venta tapadas en las fotos.
src = open('../carrusel_dic/gen.py').read().split('slides = []')[0]
exec(src)
L = '../carrusel_dic/'
BAND_SIN = BAND.replace('src="logo_g_blanco.png"', f'src="{L}logo_g_blanco.png"').replace('Preventa<br>Nogalar', 'Previsión<br>Familiar')
N, O = 'reco_nov_1er.jpg', 'reco_oct_3er.jpg'
SER = "font-family:'Liberation Serif','DejaVu Serif',serif"
X = f"""
.wrap{{position:absolute;inset:0 0 110px 0;padding:60px 56px;text-align:center}}
.gt{{{SER};font-style:italic;color:#f3d27a;font-size:92px;line-height:1;margin:0}}
.sub{{font-size:34px;line-height:1.35;margin:18px 40px 0}}
.ph{{display:flex;gap:26px;margin-top:44px;justify-content:center}}
.ph figure{{margin:0;width:470px}} .ph img{{width:470px;height:470px;object-fit:cover;border:5px solid #C9A45C;border-radius:16px;display:block}}
.ph figcaption{{margin-top:14px;font-size:30px;font-weight:700;color:#f3d27a}} .ph figcaption span{{display:block;color:#fff;font-weight:400;font-size:25px}}
.msg{{{SER};font-size:38px;line-height:1.35;margin-top:40px;font-style:italic}}
"""
def page(body, extra='', bg='#1d2618'):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}{X}{extra}</style></head>
<body style="background:{bg}">{body}{BAND_SIN}</body></html>"""

# A · Gracias a Dios + dos fotos lado a lado
A = page(f"""<div class="wrap" style="background:radial-gradient(circle at 50% 0,#3a4a30 0,#1d2618 70%)">
<p class="gt">Gracias a Dios</p>
<p class="sub">por permitirme servir a las familias de <b>Monterrey y Nuevo León</b></p>
<div class="ph"><figure><img src="{O}" style="object-position:40% 40%"><figcaption>3er lugar<span>Octubre 2026</span></figcaption></figure>
<figure><img src="{N}" style="object-position:55% 40%"><figcaption>1er lugar<span>Noviembre 2026</span></figcaption></figure></div>
<p class="msg">Este reconocimiento es de cada familia que me abrió las puertas de su casa y confió en mí.</p></div>""")

# B · Foto principal de noviembre a sangre + octubre en recuadro
B = page(f"""<div style="position:absolute;inset:0;background:url('{N}') center 30%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0,rgba(0,0,0,0) 28%,rgba(0,0,0,0) 45%,rgba(20,26,18,.95) 72%)"></div>
<div style="position:absolute;top:46px;left:0;right:0;text-align:center"><p class="gt" style="font-size:80px">Primero, gracias a Dios</p></div>
<div style="position:absolute;left:56px;right:56px;bottom:150px">
<div style="display:flex;gap:30px;align-items:flex-end">
<div style="flex:1"><div style="font-size:30px;letter-spacing:4px;color:#C9A45C;font-weight:700">RECONOCIMIENTO GAYOSSO</div>
<div style="{SER};font-size:96px;font-weight:700;color:#f3d27a;line-height:1">1er lugar</div>
<div style="font-size:34px">Noviembre 2026</div>
<p style="font-size:31px;line-height:1.4;margin:22px 0 0">Gracias a las familias de Monterrey y Nuevo León que me permitieron acompañarlas a dejar todo en orden.</p></div>
<div style="text-align:center"><img src="{O}" style="width:250px;height:250px;object-fit:cover;object-position:40% 40%;border:5px solid #C9A45C;border-radius:14px">
<div style="font-size:24px;margin-top:8px"><b style="color:#f3d27a">3er lugar</b> · Octubre</div></div></div></div>""")

# C · Marfil elegante con marco dorado y fotos tipo polaroid
C = page(f"""<div style="position:absolute;inset:28px 28px 138px;border:3px solid #C9A45C;border-radius:8px"></div>
<div class="wrap" style="color:#2F3B2A;padding-top:74px">
<p style="{SER};font-size:40px;font-style:italic;margin:0;color:#7a6331">Con gratitud a Dios</p>
<p style="{SER};font-size:74px;font-weight:700;margin:10px 0 0;line-height:1.05">Dos meses sirviendo<br>a las familias de <span style="color:#a8823a">Monterrey</span></p>
<div style="position:relative;height:560px;margin-top:40px">
<div style="position:absolute;left:40px;top:50px;transform:rotate(-4deg);background:#fff;padding:16px 16px 60px;box-shadow:0 12px 30px rgba(0,0,0,.25)"><img src="{O}" style="width:370px;height:400px;object-fit:cover;object-position:40% 40%;display:block">
<div style="position:absolute;bottom:14px;left:0;right:0;font-size:25px;font-weight:700">3er lugar · Octubre 2026</div></div>
<div style="position:absolute;right:40px;top:20px;transform:rotate(4deg);background:#fff;padding:16px 16px 60px;box-shadow:0 12px 30px rgba(0,0,0,.25)"><img src="{N}" style="width:370px;height:400px;object-fit:cover;object-position:55% 40%;display:block">
<div style="position:absolute;bottom:14px;left:0;right:0;font-size:25px;font-weight:700;color:#a8823a">1er lugar · Noviembre 2026</div></div></div>
<p style="{SER};font-size:36px;font-style:italic;line-height:1.35;margin:30px 50px 0">Cada familia que confió en mí es la razón de este reconocimiento.</p></div>""", bg='#f6f1e6')

for k, h in {'A': A, 'B': B, 'C': C}.items():
    open(f'reco_{k}.html', 'w').write(h)
