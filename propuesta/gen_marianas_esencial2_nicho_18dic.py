# 2 Esencial Pro + nicho, Mausoleo Capillas Marianas (San Pedro), formato 150 años. Cifras GCM8/MC26 confirmadas en noviembre.
exec(open('gen_nichos_150_dic.py').read().split('# ---------- A: nichos solos')[0])
top=top.replace('CAPILLAS MARIANAS SAN NICOLÁS','CAPILLAS MARIANAS · SAN PEDRO').replace('Diciembre 2026','Viernes 18 de diciembre')
top=top[:top.index('<div class="rib">')]+'<div class="rib">⏳ PRECIOS 2026 · SOLO HASTA EL 31 DE DICIEMBRE ⏳<small>Folios limitados · inventario de nichos limitado en Mausoleo Capillas Marianas</small></div>'
cita=cita.replace('Aparte hoy su folio de preventa','Aparte hoy su folio · precio 2026').replace('Av. Nogalar Sur 420 A, San Nicolás · visitas solo con folio y en el horario de su cita','Av. Lázaro Cárdenas 1005 Pte., Loma Larga, San Pedro · conozca el mausoleo con cita, sin compromiso')
def card(cls,tit,tag,lista,main,mainl,linea,extra,rg):
    t=f'<span class="tg">{tag}</span>' if tag else ''
    return f'''<div class="kc {cls}"><div class="h">{tit}{t}</div><div class="b">
<div class="l">Lista <s>{lista}</s></div><div class="v">{main} <span>al mes · {mainl}</span></div>
<div class="m">{linea}</div><div class="x">{extra}</div><div class="rg">{rg}</div></div></div>'''
cards=[
 card('','2 urnas · zona Premier sup/inf','MÁS ACCESIBLE','$135,280 · 36 × $3,760.78','$2,594.94','T. crédito 36 m','💵 Contado <b>$81,168</b> · ahorro $54,112 (40%)','Enganche 15% $12,936.15 + 35 × $2,095.66','🎁 Nicho de regalo en todas las formas de pago'),
 card('p best','⭐ 2 urnas · zona Premier medio','A LA ALTURA DE LA VISTA','$148,814.99 · 36 × $4,137.06','$2,251.87','T. crédito 48 m','💵 Contado <b>$89,288.99</b> · 💳 36 m <b>$2,854.57</b>','3 pagos de $29,760.02 · enganche $14,230.43 + 35 × $2,305.33','🎁 Nicho de regalo de contado, 3 pagos y enganche'),
 card('p','4 urnas · zona Capilla medio','PARA TODA LA FAMILIA','$245,780 · 36 × $6,832.68','$3,719.14','T. crédito 48 m','💵 Contado <b>$147,468</b> · 💳 36 m <b>$4,714.55</b>','3 pagos de $49,151.08 · junto a la capilla ecuménica','👨‍👩‍👧‍👦 4 lugares · $22,377 por lugar de contado'),
 card('','Comparativo · Nogalar San Nicolás','PREVENTA','$128,600 · 36 × $3,575.08','$1,816.24','T. crédito 48 m','💵 Contado <b>$72,016</b> · 💳 36 m <b>$2,302.35</b>','Mismo plan en la nueva casa funeraria · nicho 2 urnas, piso 5','🎁 Nicho de regalo en todas las formas de pago'),
]
B=head+'</style></head><body><div class="wrap" style="gap:10px">'+top+'''
<div class="hero"><div class="a">Protección completa para 2 personas · quedan 13 días</div><div class="b" style="font-size:38px">2 Esencial Pro + <span>nicho</span></div><div class="c">Servicio funerario y lugar de descanso en un solo plan · Mausoleo Capillas Marianas, San Pedro</div></div>
<div class="ph3" style="height:92px"><div><img src="fotos_marianas/fachada_noche.jpg"><div class="lb">Capillas Marianas · San Pedro</div></div><div><img src="fotos_marianas/sala_velacion_altar.jpg"><div class="lb">Salas de velación</div></div><div><img src="fotos_marianas/nichos_cristal_sala.jpg"><div class="lb">Mausoleo Capillas Marianas</div></div></div>
<div class="grid">'''+''.join(cards)+'''</div>
<div class="hl"><div class="t">⚠️ Mausoleo Marianas con inventario limitado</div><div class="s">Ya se agotaron los nichos de nivel medio en zona Mausoleo y los nichos grandes en zona Premier</div></div>
<div class="inc2"><div><b class="t">Cada servicio Esencial Pro incluye</b>Sala de velación 24 h (20 personas) · ataúd metálico cat. Esencial · embalsamado y arreglo estético · cafetería · traslados locales · <b>Ambivalente:</b> inhumación o cremación con urna de madera · 100% transferible</div>
<div><b class="t">Su nicho incluye</b>Construcción y espacios en nicho · ceremonias de depósito de cenizas · derecho de uso a perpetuidad con título · 📝 Anexo de Beneficiarios<br><b>✈️ Certificado vacacional</b> con tarjeta de crédito · certificados limitados</div></div>
'''+g150+cita+'''<div class="fine">Cotizador Gayosso, Capillas Marianas (GCM8/MC26): 826882 ×2 + 821961 / 821960 / 823359; comparativo Nogalar 827291 ×2 + 827302. Cifras de noviembre: se confirman al generar su folio; sujeto a disponibilidad. Zona Premier medio a 36/48 m y 4 urnas superan los 2 servicios a lista: no son nicho de regalo. Certificado Royal Holiday con tarjeta de crédito (reservación desde $3,999). No incluye: mantenimiento del nicho (2 urnas $1,150, 4 urnas $1,700 + conservación $900), apertura, grabado y trámites. Uso del paquete: 50% / 75% / 100% pagado.</div>
</div></body></html>'''
open('marianas_esencial2_nicho_18dic.html','w').write(B)
