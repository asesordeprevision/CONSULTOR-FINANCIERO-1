# 1 servicio, 3 categorías, Nogalar: todas las formas, beneficios, incluye/no incluye, cita con correo (21-dic)
import subprocess
subprocess.run(['python3','gen_1servicio_3cat_urgencia_15dic.py'],check=True)
s=open('nogalar_1servicio_3cat_urgencia_15dic.html').read()
css='''.inc{display:flex;gap:8px}
.inc>div{flex:1;border-radius:12px;padding:6px 10px;font-size:12.5px;line-height:1.32}
.inc .y{background:#eef6ef;border:2px solid #cfe3d2}
.inc .x{background:#fdecea;border:2px solid #f1c4bf}
.inc .h{font-weight:bold;font-size:14.5px;margin-bottom:2px}
.cat .im img{height:52px!important}
.g150{padding-top:6px!important;padding-bottom:6px!important}
.hl .s{font-size:13px!important}
.inc .y .h{color:#1f5f2a}.inc .x .h{color:#b3261e}
'''
R=[('</style>',css+'</style>'),
 ('Previsión Familiar · Martes 15 de diciembre','Previsión Familiar · Lunes 21 de diciembre'),
 ('<div class="hl"><div class="t">⏳ Después del 31 de diciembre esta propuesta ya no se repite</div><div class="s">Universal +$322/mes vs Esencial · Premier a 48 m solo +$60 vs Universal a 36 m · ¿Son 2? 2 Esencial Pro + nicho de 2 urnas de regalo desde 48 × $1,816.24</div></div>',
  '''<div class="inc"><div class="y"><div class="h">✅ Incluyen las 3 categorías</div>Asesoría en trámites · traslado local a funeraria y destino final · embalsamamiento · arreglo estético · sala de velación 24 h · cafetería básica · ataúd o ataúd de presentación + urna · <b>Ambivalente</b> (inhumación o cremación) · <b>100% transferible</b></div>
<div class="x"><div class="h">✖ No incluye (se contrata aparte)</div>Trámites y derechos gubernamentales · acta de defunción (salvo copia en Premier) · flores, sacerdote y oficios religiosos · embalsamamiento clínico · traslados foráneos · maniobras de nicho o destape</div></div>
<div class="hl" style="padding:6px 12px"><div class="t" style="font-size:16px">🔒 Precio congelado · sin intereses · pagos anticipados sin penalización · 5 días hábiles para cancelar</div><div class="s">Protección del titular · Anexo de beneficiarios en cada contrato · Gayosso Contigo · contado diferido: 1ª mensualidad + 55 días al precio de contado<br>✈️ Con tarjeta de crédito: Certificado Vacacional Royal Holiday · <b>certificados limitados</b> (reservación desde $3,999)</div></div>'''),
 ('<div class="t">📅 Aparte HOY su folio · quedan pocos</div><div class="s">Visita sin compromiso con folio: L–V 9:00–16:00 · sáb 9:00–13:00, en el horario de su cita</div>',
  '<div class="t">📅 Separe HOY su cita con su correo electrónico</div><div class="s">Visita sin compromiso a Nogalar: L–V 9:00–16:00 · sáb 9:00–13:00 · precio 2026 hasta el 31 de diciembre</div>'),
 ('<div><b class="n">1</b>Folio con INE y correo · <b>sin pago ni compromiso</b></div><div><b class="n">2</b>Le respeta el precio <b>30 días</b></div><div><b class="n">3</b>Firma desde su celular · solo se carga el primer pago</div>',
  '<div><b class="n">1</b>Su <b>correo electrónico</b> y separamos día y hora</div><div><b class="n">2</b>Su <b>INE</b> para validar folio y recibirle en las instalaciones</div><div><b class="n">3</b>Sin pago ni compromiso · precio respetado <b>30 días</b></div>'),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b,1)
s=s.replace('<div class="c">Las 3 son Ambivalentes: al momento se elige inhumación o cremación · 100% transferibles</div>','',1)
open('nogalar_1servicio_3cat_completa_21dic.html','w').write(s)
