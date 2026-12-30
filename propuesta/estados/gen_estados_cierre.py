# Estados de WhatsApp 1080x1920 para el cierre de preventa (30 y 31 dic 2026)
import os
D=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(D)
def f(x): return 'file://'+os.path.join(P,x)
CSS="""*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Georgia,'Times New Roman',serif;color:#fff;overflow:hidden;position:relative;background:#0f2e22}
.bg{position:absolute;inset:0;background:url('%s') center/cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,30,20,.88) 0%%,rgba(8,30,20,.35) 30%%,rgba(8,30,20,.2) 38%%,rgba(8,30,20,.9) 55%%,rgba(8,30,20,.97) 100%%)}
.w{position:absolute;left:70px;right:70px}
.top{top:280px;display:flex;align-items:center;gap:22px}.top img{width:110px;height:110px;border-radius:14px;border:2px solid #c9a24a}
.top .t{font-size:34px;line-height:1.2}.top .t b{color:#e9c770;font-size:38px}
.tag{top:440px;display:inline-block;background:#b3261e;border:3px solid #e9c770;border-radius:60px;padding:16px 34px;font-family:Arial,sans-serif;font-weight:700;font-size:38px;letter-spacing:1px}
.mid{top:720px}
h1{font-size:76px;line-height:1.08;margin-bottom:22px}h1 span{color:#e9c770}
.sub{font-family:Arial,sans-serif;font-size:36px;line-height:1.35;color:#f2eee2;margin-bottom:26px}
.price{font-family:Arial,sans-serif;font-size:34px;color:#f2eee2}.price b{font-size:84px;color:#e9c770;font-family:Georgia,serif}
.bar{margin-top:26px;font-family:Arial,sans-serif;font-size:30px;line-height:1.45;color:#e8e3d4;border-left:5px solid #c9a24a;padding-left:22px}
.cta{bottom:470px;background:#1f7a4d;border-radius:20px;padding:22px 30px;font-family:Arial,sans-serif;font-size:40px;font-weight:700;text-align:center;border:3px solid #e9c770}
.cta small{display:block;font-size:28px;font-weight:400;margin-top:6px;color:#e8f3ea}
.fine{bottom:345px;font-family:Arial,sans-serif;font-size:20px;line-height:1.35;color:#e0dccd}
"""
def page(foto,tag,h1,sub,extra):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS%f(foto)}</style></head><body>
<div class="bg"></div><div class="sh"></div>
<div class="w top"><img src="{f('logo_150_gayosso.jpg')}"><div class="t"><b>Capillas Marianas Nogalar</b><br>Previsión Familiar Gayosso · San Nicolás</div></div>
<div class="w tag">{tag}</div>
<div class="w mid"><h1>{h1}</h1><div class="sub">{sub}</div>
<div class="price">2 Esencial Pro + nicho para 2 urnas de regalo<br>desde <b>$1,816</b> al mes</div>
<div class="bar">{extra}</div></div>
<div class="w cta">Aparte su folio hoy con su correo<small>Firma presencial en Nogalar o en línea desde su celular</small></div>
<div class="w fine">48 mensualidades con tarjeta de crédito, precio de preventa sobre lista $128,600. Folio sin pago ni compromiso, respeta la propuesta hasta el 31 de diciembre de 2026. Visitas solo con folio y cita. Certificado vacacional limitado con tarjeta de crédito, sujeto a condiciones de Royal Holiday. Abraham Cutipa · WhatsApp 81 1627 6206.</div>
</body></html>"""
V={
 'estado_30dic':page('fotos_nogalar/fachada_letras_vertical_dia.jpg','⏳ ÚLTIMOS 2 DÍAS · PRECIOS 2026',
   'Cierre el año con su familia <span>protegida</span>',
   'Gayosso confirmó: a partir del 1 de enero de 2027 entra en vigor un incremento de precios.',
   'Con su plan firmado antes del 31, su precio queda congelado.<br>✈️ + Certificado vacacional de obsequio · limitado'),
 'estado_31dic':page('fotos_nogalar/nichos_madera_cristal.jpg','🔔 HOY ÚLTIMO DÍA · PRECIOS 2026',
   'Hoy es el último día del <span>precio 2026</span>',
   'Mañana, 1 de enero, entra en vigor el incremento de precios de Gayosso.',
   'Lo que deje resuelto hoy, su familia ya no lo tendrá que decidir mañana.<br>✈️ + Certificado vacacional de obsequio · limitado'),
}
for k,v in V.items(): open(os.path.join(D,k+'.html'),'w').write(v)
