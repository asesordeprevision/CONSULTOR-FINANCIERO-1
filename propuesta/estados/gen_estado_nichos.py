# Estado de WhatsApp 1080x1920: nichos Nogalar con precio (cifras confirmadas), válido 30-31 dic 2026
import os
D=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(D)
def f(x): return 'file://'+os.path.join(P,x)
cards=[('2 urnas · nivel superior','$25,600','36 × $818.43','Más accesible'),
       ('2 urnas · nivel medio','$34,564','36 × $1,105.01','A la altura de la vista'),
       ('4 urnas · nivel superior','$51,200','36 × $1,636.86','$12,800 por lugar')]
c=''.join(f'<div class="c"><div class="n">{a}<span>{d}</span></div><div class="p"><b>{b}</b><small>de contado · o {m}</small></div></div>' for a,b,m,d in cards)
html=f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;font-family:Arial,sans-serif;color:#fff;overflow:hidden;position:relative;background:#0f2e22}}
.bg{{position:absolute;inset:0;background:url('{f('fotos_nogalar/nichos_madera_cristal.jpg')}') center 40%/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,30,20,.9) 0%,rgba(8,30,20,.3) 18%,rgba(8,30,20,.75) 27%,rgba(8,30,20,.94) 40%,rgba(8,30,20,.97) 100%)}}
.w{{position:absolute;left:70px;right:70px}}
.top{{top:280px;display:flex;align-items:center;gap:22px;font-family:Georgia,serif}}.top img{{width:110px;height:110px;border-radius:14px;border:2px solid #c9a24a}}
.top .t{{font-size:34px;line-height:1.2}}.top .t b{{color:#e9c770;font-size:38px}}
.tag{{top:420px;background:#b3261e;border:3px solid #e9c770;border-radius:60px;padding:14px 30px;font-weight:700;font-size:34px;text-align:center}}
.mid{{top:540px}}h1{{font-family:Georgia,serif;font-size:60px;line-height:1.08;margin-bottom:12px}}h1 span{{color:#e9c770}}
.sub{{font-size:28px;line-height:1.35;color:#f2eee2;margin-bottom:18px}}
.c{{display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.07);border:2px solid rgba(233,199,112,.55);border-radius:18px;padding:12px 24px;margin-bottom:12px}}
.n{{font-size:34px;font-weight:700}}.n span{{display:block;font-size:24px;font-weight:400;color:#e9c770;margin-top:4px}}
.p{{text-align:right}}.p b{{font-family:Georgia,serif;font-size:48px;color:#e9c770}}.p small{{display:block;font-size:24px;color:#e8e3d4}}.p i{{display:block;font-style:normal;font-size:26px;margin-top:4px}}
.bar{{margin-top:10px;font-size:26px;line-height:1.4;color:#e8e3d4;border-left:5px solid #c9a24a;padding-left:20px}}
.cta{{bottom:450px;background:#1f7a4d;border-radius:20px;padding:20px 28px;font-size:38px;font-weight:700;text-align:center;border:3px solid #e9c770}}
.cta small{{display:block;font-size:27px;font-weight:400;margin-top:6px;color:#e8f3ea}}
.fine{{bottom:345px;font-size:19px;line-height:1.35;color:#e0dccd}}
</style></head><body><div class="bg"></div><div class="sh"></div>
<div class="w top"><img src="{f('logo_150_gayosso.jpg')}"><div class="t"><b>Mausoleo Nogalar</b><br>Capillas Marianas · San Nicolás</div></div>
<div class="w tag">⏳ PRECIOS 2026 · HASTA EL 31 DE DICIEMBRE</div>
<div class="w mid"><h1>Un lugar propio para su familia,<br><span>a perpetuidad</span></h1>
<div class="sub">Se paga una sola vez. Nichos de madera y cristal en la nueva casa funeraria Gayosso.</div>
{c}<div class="bar">Desde el 1 de enero sube el precio: con su folio, el suyo queda congelado.<br>✈️ + Certificado vacacional de obsequio · limitado</div></div>
<div class="w cta">Aparte su nicho con su correo<small>Firma presencial en Nogalar o en línea desde su celular</small></div>
<div class="w fine">Lista: 2 urnas sup. $32,000 · medio $43,205 · 4 urnas sup. $64,000. Mensualidades con tarjeta de crédito; cuota anual aparte. Folio sin pago, precio respetado al 31-dic-2026. Certificado limitado con TDC (Royal Holiday). Abraham Cutipa · WhatsApp 81 1627 6206.</div>
</body></html>"""
open(os.path.join(D,'estado_nichos_cierre.html'),'w').write(html)
