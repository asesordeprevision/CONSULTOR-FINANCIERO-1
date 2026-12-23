# 22-dic: 2 Esencial Pro + nicho chico 2 urnas zona Mausoleo piso 5 NIVEL MEDIO de regalo (Nogalar 827291x2 + 827303), formato "150 años".
# Solo cifras confirmadas (Cotizador 21/27-nov): lista, TDC 48, TDC 36, contado. Imagen A = propuesta; imagen B = superior vs medio.
import re
src=open('gen_esencial2_nicho_contrato_150_dic.py').read()
def rep(s,a,b):
    assert a in s, a[:70]; return s.replace(a,b)
CITA='''<div class="cita"><div class="t">📅 Separe hoy su cita con su correo electrónico</div><div class="s">Después le pido su INE para validar su folio · sin pago ni compromiso · le respeta precio y regalo 30 días</div>
 <div class="stp"><div><b class="n">🏛️ Conózcalo</b>Mié 23 9:00–16:00 · <b>jue 24 9:00–13:00</b> · sáb 26 9:00–13:00, con folio y cita</div><div><b class="n">💻 O en línea</b>Correo <b>"Asegura hoy la paz del mañana"</b> y firma desde su celular</div><div><b class="n">✅ Sin riesgo</b>Solo se carga el primer pago · <b>5 días hábiles</b> para cancelar</div></div></div>
'''
def base(rows,hero,hl,outname,inc='Nicho chico <b>nivel medio, a la altura de la vista</b> · 2 espacios',pad='7px'):
    s=src
    i=s.index('rows=['); j=s.index("tr=''.join")
    s=s[:i]+'rows='+repr(rows)+'\n'+s[j:]
    s=rep(s,'🎁 PREVENTA · PRECIOS 2026 HASTA EL 31 DE DICIEMBRE 🎁<small>Folios limitados · su folio le respeta esta propuesta 30 días · cita presencial sin compromiso</small>',
          '⏳ PREVENTA · PRECIOS 2026 SOLO HASTA EL JUEVES 31 ⏳<small>Folios limitados · los niveles medios se apartan primero · en enero aplica precio nuevo</small>')
    s=rep(s,'<div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 nivel superior</div>',hero)
    s=rep(s,'<div class="t">🎁 Los 2 servicios a lista cuestan $96,600: en TODAS las opciones paga menos · ¡nicho de regalo!</div>',hl)
    s=rep(s,'Construcción del nicho chico · 2 espacios',inc)
    s=rep(s,'claves 827291 ×2 + 827302','claves 827291 ×2 + 827303')
    s=rep(s,"open('esencial2_nicho_contrato_150_dic.html','w')",f"open('{outname}','w')")
    k=s.index("'''<div class=\"cita\">"); m=s.index('<div class="foot">',k)
    s=s[:k]+"'''"+CITA+s[m:]
    s=s.replace('.tbl table{font-size:14px}','.tbl table{font-size:17px}').replace('.tbl td.m{font-size:16px}','.tbl td.m{font-size:21px}').replace('.tbl td,.tbl th{padding:3px 8px}','.tbl td,.tbl th{padding:'+pad+' 8px}')
    exec(compile(s,'g','exec'),{})
rowsA=[('l','Precio de lista (2 Esencial $96,600 + nicho medio $43,205)','<s>$139,805</s>','36 × $3,886.58','—'),
 ('s','💳 T. crédito 48 meses sin enganche <span class="tg">MÁS ACCESIBLE</span>','48 × $1,974.49','menos de $65 diarios por todo','$44,877 (32%)'),
 ('','💳 T. crédito 36 meses sin enganche','36 × $2,502.96','$1,383.62 menos al mes que lista','$49,771 (36%)'),
 ('','⏳ Contado diferido','1ª mensualidad hoy','y 55 días para liquidar al precio de contado','$61,514 (44%)'),
 ('s','💵 Contado <span class="tg">MAYOR AHORRO</span>','$78,290.80','$27,048 por servicio + nicho $24,194.80','$61,514 (44%)')]
base(rowsA,'<div class="c">Nicho para 2 urnas · Mausoleo Nogalar, piso 5 · <b>nivel medio, a la altura de la vista</b></div>',
 '<div class="t">🎁 Los 2 servicios a lista cuestan $96,600: en TODAS las opciones paga menos · ¡nicho de regalo!</div>',
 'esencial2_nicho_med_150_nogalar_22dic.html')
rowsB=[('l','Precio de lista · superior / medio','<s>$128,600</s> / <s>$139,805</s>','2 Esencial $96,600 + nicho $32,000 / $43,205','—'),
 ('','💳 T. crédito 48 meses · nivel SUPERIOR','48 × $1,816.24','el más accesible','$41,281 (32%)'),
 ('s','💳 T. crédito 48 meses · nivel MEDIO <span class="tg">A LA VISTA</span>','48 × $1,974.49','solo $158.25 más al mes','$44,877 (32%)'),
 ('','💳 T. crédito 36 meses · superior / medio','$2,302.35 / $2,502.96','diferencia $200.61 al mes','$45,782 / $49,771'),
 ('','💵 Contado · nivel SUPERIOR','$72,016','nicho en paquete $17,920','$56,584 (44%)'),
 ('s','💵 Contado · nivel MEDIO <span class="tg">MAYOR AHORRO</span>','$78,290.80','solo $6,274.80 más que el superior','$61,514 (44%)')]
base(rowsB,'<div class="c">Elija el nivel de su nicho para 2 urnas · Mausoleo Nogalar, piso 5 · <b>superior o medio</b></div>',
 '<div class="t">🎁 En los 2 niveles y en todas las opciones paga menos que los 2 servicios a lista ($96,600) · ¡nicho de regalo!</div>',
 'esencial2_nicho_sup_vs_med_150_nogalar_22dic.html',inc='Nicho chico <b>nivel superior o medio</b> (a la altura de la vista) · 2 espacios',pad='3px')

import pathlib
p=pathlib.Path('esencial2_nicho_sup_vs_med_150_nogalar_22dic.html');p.write_text(p.read_text().replace('claves 827291 ×2 + 827303','claves 827291 ×2 + 827302 (superior) o 827303 (medio)'))
