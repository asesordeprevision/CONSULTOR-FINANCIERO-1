# 22-dic: 2 Universal Pro + nicho chico 2 urnas zona Mausoleo piso 5 NIVEL INFERIOR de regalo (Nogalar 827292x2 + 827304, 30%), formato "150 años".
# Cifras CONFIRMADAS con Cotizador 22-dic (M036, D048, D036, D035, D020, D012, P003, P001).
src=open('gen_esencial2_nicho_contrato_150_dic.py').read()
def rep(s,a,b):
    assert a in s, a[:70]; return s.replace(a,b)
rows=[('l','Precio de lista (2 Universal $124,600 + nicho $37,600)','<s>$162,200</s>','36 × $4,509.16','—'),
 ('s','💳 T. crédito 48 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','48 × $2,290.78','menos de $76 diarios por todo','$52,066 (32%)'),
 ('','💳 T. crédito 36 meses sin enganche','36 × $2,903.90','$1,605.26 menos al mes que lista','$57,743 (36%)'),
 ('','📅 35 meses · enganche 15%','$14,476.35 + 35 × $2,345.17','precio $96,509','$65,691 (40%)'),
 ('','📅 35 meses · enganche 20%','$19,301.80 + 35 × $2,200.41','precio $96,509','$65,691 (40%)'),
 ('','📅 12 meses · enganche 15%','$14,476.35 + 11 × $7,460.15','precio $96,509','$65,691 (40%)'),
 ('','💵 3 exhibiciones al precio de contado','3 × $30,274.31','precio $90,832','$71,368 (44%)'),
 ('','⏳ Contado diferido','1ª mensualidad hoy','y 55 días para liquidar al precio de contado','$71,368 (44%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$90,832.01','$34,888 por servicio + nicho $21,056','$71,368 (44%)')]
s=src
i=s.index('rows=['); j=s.index("tr=''.join")
s=s[:i]+'rows='+repr(rows)+'\n'+s[j:]
R=[('🎁 PREVENTA · PRECIOS 2026 HASTA EL 31 DE DICIEMBRE 🎁<small>Folios limitados · su folio le respeta esta propuesta 30 días · cita presencial sin compromiso</small>',
    '⏳ PREVENTA · PRECIOS 2026 SOLO HASTA EL JUEVES 31 ⏳<small>Folios limitados · su folio le respeta esta propuesta 30 días · en enero aplica precio nuevo</small>'),
 ('2 Esencial Pro + <span>¡nicho de regalo!</span>','2 Universal Pro + <span>¡nicho de regalo!</span>'),
 ('<div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div>','<div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 · nivel inferior</div>'),
 ('Sala de velación Estándar 24 h (20 personas) · ataúd metálico cat. Esencial · urna de madera','Sala de velación 24 h para <b>40 personas</b> · ataúd de <b>metal o madera</b> cat. Universal · urna de madera cat. Universal'),
 ('Construcción del nicho chico · 2 espacios','Nicho chico <b>nivel inferior</b> · 2 espacios'),
 ('<div class="t">🎁 Los 2 servicios a lista cuestan $96,600: en TODAS las opciones paga menos · ¡nicho de regalo!</div>','<div class="t">🎁 Los 2 servicios a lista cuestan $124,600: en TODAS las opciones paga menos · ¡nicho de regalo!</div>'),
 ('claves 827291 ×2 + 827302','claves 827292 ×2 + 827304'),
 ("open('esencial2_nicho_contrato_150_dic.html','w')","open('universal2_nicho_inf_150_nogalar_22dic.html','w')")]
for a,b in R: s=rep(s,a,b)
CITA='''<div class="cita"><div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · sin pago ni compromiso · le respeta precio y regalo 30 días</div>
 <div class="stp"><div><b class="n">🏛️ Visítenos</b>Mié 23 9:00–16:00 · <b>jue 24 9:00–13:00</b> · sáb 26 9:00–13:00, con folio y cita</div><div><b class="n">💻 O en línea</b>Correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular</div><div><b class="n">✅ Sin riesgo</b>Solo se carga el primer pago · <b>5 días hábiles</b> para cancelar</div></div></div>
'''
k=s.index("'''<div class=\"cita\">"); m=s.index('<div class="foot">',k)
s=s[:k]+"'''"+CITA+s[m:]
exec(compile(s,'g','exec'),{})
