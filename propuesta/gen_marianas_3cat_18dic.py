# Capillas Marianas (San Pedro, GCM8): 2 Esencial / Universal 2+1 / Premier 2+1, formato "150 años", viernes 18-dic. Solo cifras confirmadas GCM8.
import subprocess,re
subprocess.run(['python3','gen_3cat_preventa_16dic.py'],check=True)
s=open('nogalar_3cat_preventa_16dic.html').read()
R=[('CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR','CAPILLAS MARIANAS · SAN PEDRO'),
 ('Previsión Familiar · Miércoles 16 de diciembre','Previsión Familiar · Viernes 18 de diciembre'),
 ('⏳ PRECIO DE PREVENTA 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · Nueva casa funeraria Gayosso en San Nicolás · en enero aplica precio nuevo</small>',
  '⏳ PRECIOS 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · Capillas Marianas, San Pedro · en enero aplica precio nuevo</small>'),
 ('<div class="a">Preventa con precio 2026 · quedan 15 días</div>','<div class="a">Capillas Marianas · precio 2026 · quedan 13 días</div>'),
 ('<b>Multiplaza:</b> agencias de su categoría o inferior','<b>Multiplaza:</b> red de 24 agencias Gayosso en México'),
 ('<b>Sala Premier</b> 24 h · <b>60 personas</b>','<b>Sala Premier</b> 24 h · <b>60 personas</b>'),
 ('<tr class="s"><td>💳 T. crédito 36 meses</td><td class="m">36 × $1,976.51</td><td class="m">36 × $3,186.93</td><td class="m">36 × $4,210.02</td></tr>',
  '<tr class="s"><td>💳 T. crédito 36 meses</td><td class="m">36 × $1,976.51</td><td class="na">en folio</td><td class="m">36 × $4,210.02</td></tr><tr class=""><td>🏦 Débito 36 meses</td><td class="na">en folio</td><td class="m">36 × $3,360.13</td><td class="na">en folio</td></tr>'),
 ('<td class="m">3 × $20,605.94</td><td class="m">3 × $33,225.01</td><td class="m">3 × $43,891.14</td>','<td class="na">en folio</td><td class="m">3 × $33,225</td><td class="na">en folio</td>'),
 ('<div class="t">⏳ Después del 31 de diciembre esta propuesta ya no se repite</div><div class="s">🎁 El 3º de regalo es 100% transferible: usted decide quién lo usa, sin costo · Universal: +$955/mes vs 2 Esencial (48 m) · Premier: +$807/mes vs Universal · Con tarjeta de crédito: Certificado Vacacional Royal Holiday (reservación desde $3,999)</div>',
  '<div class="t">🎁 Paga menos que 2 a lista y se lleva 3 · el 3º es 100% transferible</div><div class="s">Universal: +$955/mes vs 2 Esencial (48 m) · Premier: +$807/mes vs Universal · Ambivalente: inhumación o cremación · ✈️ Con T. de crédito: Certificado Vacacional Royal Holiday · <b>certificados limitados</b> (reservación desde $3,999) · 📝 Anexo de beneficiarios en cada contrato</div>'),
 ('<div class="s">Visita sin compromiso con folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita</div>',
  '<div class="s">Conozca las salas sin compromiso con cita · Av. Lázaro Cárdenas 1005 Pte., Col. Loma Larga, San Pedro Garza García</div>'),
 ('Cotizador Gayosso, Marianas Nogalar (FCN1), claves 827291 ×2 / 827292 ×3 / 827294 ×3; precios sujetos a confirmación en su folio.',
  'Cotizador Gayosso, Capillas Marianas (GCM8), claves 826882 ×2 / 826885 ×3 / 826890 ×3; precios sujetos a confirmación en su folio. Enganche 15%/20% y opciones "en folio": se confirman al generar su folio. Certificado vacacional: titular del contrato, sujeto a disponibilidad y condiciones de Royal Holiday.'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
# enganche rows: no captura GCM8 -> en folio
s=re.sub(r'<tr class=""><td>📅 35 meses · enganche 15%.*?</tr><tr class=""><td>📅 35 meses · enganche 20%.*?</tr><tr class=""><td>📅 24 meses.*?</tr><tr class=""><td>📅 12 meses.*?</tr>',
 '<tr class=""><td>📅 35 meses con enganche 15% o 20%</td><td class="na">en folio</td><td class="na">en folio</td><td class="na">en folio</td></tr>',s,flags=re.S)
assert 'con enganche 15% o 20%' in s
F='<div style="display:flex;gap:8px;height:96px">'+''.join(f'<div style="flex:1;position:relative;border-radius:10px;overflow:hidden"><img src="fotos_marianas/{f}" style="width:100%;height:100%;object-fit:cover;object-position:{o}"><div style="position:absolute;left:0;right:0;bottom:0;padding:3px 8px;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-size:13px;font-weight:700">{t}</div></div>' for f,o,t in [('fachada_noche.jpg','50% 35%','Capillas Marianas · San Pedro'),('sala_velacion_altar.jpg','50% 50%','Salas de velación'),('sala_nichos_iluminados.jpg','50% 50%','Mausoleo Capillas Marianas')])+'</div>'
s=s.replace('<div class="cats">',F+'<div class="cats">',1)
open('marianas_3cat_2mas1_esencial2_18dic.html','w').write(s)
