# Estado de WhatsApp 1080x1920: nichos Nogalar con precio (cifras confirmadas), válido 30-31 dic 2026
import os
D=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(D)
def f(x): return 'file://'+os.path.join(P,x)
cards=[('Universal Pro 2+1','$2,514','al mes · 48 meses','o $99,685 de contado','Sala para 40 · ataúd de metal o madera','2 a lista: $124,600'),
       ('Premier Pro 2+1','$3,321','al mes · 48 meses','o $131,687 de contado','Sala Premier para 60 · Multiplaza','2 a lista: $164,600')]
c=''.join(f'<div class="c"><div class="n">{n}<span>{d}</span><em>{l}</em></div><div class="p"><b>{p}</b><small>{m}</small><small>{k}</small></div></div>' for n,p,m,k,d,l in cards)
html=f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;font-family:Arial,sans-serif;color:#fff;overflow:hidden;position:relative;background:#0f2e22}}
.bg{{position:absolute;inset:0;background:url('{f('fotos_nogalar/sala_catafalco_frente.jpg')}') center 35%/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,30,20,.9) 0%,rgba(8,30,20,.3) 18%,rgba(8,30,20,.75) 27%,rgba(8,30,20,.94) 40%,rgba(8,30,20,.97) 100%)}}
.w{{position:absolute;left:70px;right:70px}}
.top{{top:280px;display:flex;align-items:center;gap:22px;font-family:Georgia,serif}}.top img{{width:110px;height:110px;border-radius:14px;border:2px solid #c9a24a}}
.top .t{{font-size:34px;line-height:1.2}}.top .t b{{color:#e9c770;font-size:38px}}
.tag{{top:420px;background:#b3261e;border:3px solid #e9c770;border-radius:60px;padding:14px 30px;font-weight:700;font-size:34px;text-align:center}}
.mid{{top:540px}}h1{{font-family:Georgia,serif;font-size:60px;line-height:1.08;margin-bottom:12px}}h1 span{{color:#e9c770}}
.sub{{font-size:28px;line-height:1.35;color:#f2eee2;margin-bottom:18px}}
.c{{display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.07);border:2px solid rgba(233,199,112,.55);border-radius:18px;padding:20px 24px;margin-bottom:14px}}
.n{{font-size:34px;font-weight:700}}.n em{{display:block;font-style:normal;font-size:23px;color:#e8e3d4;margin-top:4px;text-decoration:line-through}}.n span{{display:block;font-size:24px;font-weight:400;color:#e9c770;margin-top:4px}}
.p{{text-align:right}}.p b{{font-family:Georgia,serif;font-size:64px;color:#e9c770}}.p small{{display:block;font-size:24px;color:#e8e3d4}}.p i{{display:block;font-style:normal;font-size:26px;margin-top:4px}}
.bar{{margin-top:10px;font-size:26px;line-height:1.4;color:#e8e3d4;border-left:5px solid #c9a24a;padding-left:20px}}
.cta{{bottom:450px;background:#1f7a4d;border-radius:20px;padding:20px 28px;font-size:38px;font-weight:700;text-align:center;border:3px solid #e9c770}}
.cta small{{display:block;font-size:27px;font-weight:400;margin-top:6px;color:#e8f3ea}}
.fine{{bottom:345px;font-size:19px;line-height:1.35;color:#e0dccd}}
</style></head><body><div class="bg"></div><div class="sh"></div>
<div class="w top"><img src="{f('logo_150_gayosso.jpg')}"><div class="t"><b>Capillas Marianas Nogalar</b><br>Previsión Familiar Gayosso · San Nicolás</div></div>
<div class="w tag">⏳ PREVENTA · HASTA EL 31 DE DICIEMBRE</div>
<div class="w mid"><h1>Contrate 2 servicios,<br><span>el 3º es de regalo</span></h1>
<div class="sub">Proteja a 3 integrantes de su familia por menos de lo que cuestan 2 a precio de lista.</div>
{c}<div class="bar">Sin enganche · precio congelado · el 3º servicio se asigna a quien usted decida.<br>Desde el 1 de enero sube el precio: con su folio, el suyo queda congelado.<br>✈️ + Certificado vacacional de obsequio · limitado</div></div>
<div class="w cta">Aparte su folio con su correo<small>Firma presencial en Nogalar o en línea desde su celular</small></div>
<div class="w fine">3 servicios por contrato. Lista: Universal $186,900 · Premier $246,900. 48 mensualidades con tarjeta de crédito: $2,514.06 / $3,321.14. Multiplaza (solo Premier): red de 24 agencias Gayosso en México. Folio sin pago, precio respetado al 31-dic-2026. Certificado limitado con TDC (Royal Holiday). Abraham Cutipa · WhatsApp 81 1627 6206.</div>
</body></html>"""
open(os.path.join(D,'estado_2mas1_cierre.html'),'w').write(html)
