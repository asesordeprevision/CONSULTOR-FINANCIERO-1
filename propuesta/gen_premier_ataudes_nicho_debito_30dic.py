# Premier Pro: presentación de ataúdes y urna + nicho (Nogalar), 30-dic. Base CSS: esencial2_nicho_2zonas_150_nogalar_dic.html
s=open('esencial2_nicho_2zonas_150_nogalar_dic.html').read()
head=s[:s.index('</style>')]+'''
.blk,.ni,.cmp,.hl,.cita{flex-shrink:0}
.blk{border:3px solid #c9a24a;border-radius:16px;overflow:hidden;background:#fff}
.blk .h{background:#1f5f2a;color:#fff;font-weight:bold;font-size:17px;padding:6px 12px;letter-spacing:1px;display:flex;justify-content:space-between}
.blk .h span{color:#f3d27a;font-weight:normal;font-size:14px;letter-spacing:0}
.row{display:flex;gap:10px;padding:8px 10px}
.pc{flex:1;text-align:center}
.pc .im{height:104px;border-radius:12px;background:radial-gradient(ellipse at center,#fff 40%,#f1ebdd 100%);display:flex;align-items:center;justify-content:center;border:1px solid #e9dfc6}
.pc img{max-width:94%;max-height:96px;object-fit:contain}
.pc .n{font-size:19px;font-weight:bold;color:#1f5f2a;margin-top:2px}
.pc .m{font-size:13.5px;color:#6b4c10;font-weight:bold;letter-spacing:.5px}
.pc .d{font-size:12.5px;color:#444;line-height:1.25}
.urn .im{height:104px}
.note{background:#fff8e1;border-top:1px solid #ecdcae;padding:6px 12px;font-size:13px;line-height:1.3}
.cmp{width:100%;border-collapse:collapse;font-size:13px}
.cmp th{background:#b8892f;color:#fff;padding:4px 6px;font-size:12.5px}
.cmp td{padding:4px 6px;border-bottom:1px solid #eee;text-align:center}
.cmp td:first-child{text-align:left;font-weight:bold}
.cmp tr.p td{background:#eef6ef;color:#1f5f2a;font-weight:bold}
.ni{display:flex;gap:10px;border:3px solid #c9a24a;border-radius:16px;overflow:hidden;background:#fff}
.ni .f{width:230px;background:url('fotos_nogalar/nichos_madera_cristal.jpg') center/cover}
.ni .t{flex:1;padding:8px 10px 8px 0;font-size:13.5px;line-height:1.3}
.ni .t .a{font-size:19px;font-weight:bold;color:#1f5f2a}
.ni .o{display:flex;gap:7px;margin-top:2px}
.ni .o div{flex:1;display:flex;flex-direction:column;background:#eef6ef;border-radius:10px;padding:5px 7px;font-size:12.5px;line-height:1.28}
.ni .o div.g{background:#fff8e1;border:2px solid #c9a24a}
.ni .o b.k{display:block;color:#6b4c10;font-size:13px}
.ni .o b.v{font-size:17px;color:#111}
'''
H=head+'''</style></head><body><div class="wrap" style="gap:6px">
<div class="top"><img src="logo.jpg"><div class="r"><div class="k">CAPILLAS MARIANAS SAN NICOLÁS · NOGALAR</div><div class="d">Propuesta personalizada · Miércoles 30 de diciembre</div></div></div>
<div class="rib">⏳ PRECIO DE PREVENTA 2026 · ÚLTIMO DÍA: MAÑANA JUEVES 31 ⏳<small>Gayosso confirmó: el 1 de enero de 2027 entra en vigor un incremento de precios</small></div>
<div class="hero"><div class="a">La categoría más completa de Gayosso</div><div class="b" style="font-size:40px">Premier Pro · <span>lo mejor para su familia</span></div><div class="c">Su familia elige el día que se necesite: <b>inhumación o cremación</b>, sin pagar más</div></div>
<div class="blk"><div class="h">SI ELIGEN INHUMACIÓN · ATAÚD DE LUJO <span>a elección: metal o madera</span></div>
<div class="row">
<div class="pc"><div class="im"><img src="ataudes/celesti.jpg"></div><div class="n">Celesti</div><div class="m">METAL · CATEGORÍA PREMIER</div></div>
<div class="pc"><div class="im"><img src="ataudes/eternus.jpg"></div><div class="n">Eternus</div><div class="m">MADERA · CATEGORÍA PREMIER</div></div>
</div></div>
<div class="blk"><div class="h">SI ELIGEN CREMACIÓN · PRESENTACIÓN DE LUJO + URNA <span>la velación luce igual de digna</span></div>
<div class="row">
<div class="pc"><div class="im"><img src="ataudes/aztran_cr.jpg"></div><div class="n">Aztran Cr</div><div class="m">ATAÚD DE PRESENTACIÓN</div></div>
<div class="pc"><div class="im"><img src="ataudes/sacrum_cr.jpg"></div><div class="n">Sacrum Cr</div><div class="m">ATAÚD DE PRESENTACIÓN</div></div>
<div class="pc urn" style="flex:.75"><div class="im"><img src="ataudes/pacis.jpg"></div><div class="n">Pacis</div><div class="m">URNA PREMIER</div></div>
</div>
<div class="note">🛡️ <b>Garantía del contrato:</b> si un modelo cambia, se entrega uno de la <b>misma especie y calidad, o superior</b>. El ataúd de presentación se usa solo para la velación.</div></div>
<table class="cmp"><tr><th>Categoría</th><th>Inhumación</th><th>Cremación (presentación)</th><th>Urna</th><th>Sala</th></tr>
<tr class="p"><td>⭐ Premier Pro</td><td>Celesti (metal) · Eternus (madera)</td><td>Aztran Cr · Sacrum Cr</td><td>Pacis</td><td>Premier · 60 personas</td></tr>
<tr><td>Universal Pro</td><td>Legatum · Stella</td><td>Requiem Cr · Lucendi Cr</td><td>Aural</td><td>Estándar · 40</td></tr>
<tr><td>Esencial Pro</td><td>Iter Pax (metal)</td><td>Renasce Cr</td><td>Oblatio</td><td>Estándar · 20</td></tr></table>
<div class="ni"><div class="f"></div><div class="t"><div class="a">Y el lugar para las cenizas: su nicho en Mausoleo Nogalar</div>2 Premier Pro + nicho para 2 urnas, piso 5 nivel superior, a perpetuidad, con 2 ceremonias de depósito · lista <s>$196,600</s> · <b>todo con débito</b>
<div class="o">
<div class="g"><b class="k">⭐ Contado</b><b class="v">$110,096</b>ahorra $86,504 (44%)</div>
<div><b class="k">Débito 36 m</b><b class="v">36 × $3,711.06</b>sin enganche</div>
<div><b class="k">Débito 35 m</b><b class="v">35 × $2,842.54</b>+ enganche $17,546.55</div>
</div><div style="font-size:12px;margin-top:4px;color:#555">También: 3 exhibiciones de $36,695 · débito 24 m $17,546.55 + 23 × $4,316.45 · débito 12 m $17,546.55 + 11 × $9,042.32</div></div></div>
<div class="hl"><div class="t" style="font-size:16px">💳 Con débito: sin intereses · al firmar solo se carga el primer pago</div><div class="s" style="font-size:12.5px">🔒 Precio congelado · 📍 Multiplaza: red de 24 agencias Gayosso · 📝 Anexo de beneficiarios · 5 días hábiles para cancelar</div></div>
<div class="cita"><div class="t">✅ Mañana jueves 31 termina la preventa: elija cómo firmar</div>
 <div class="stp"><div><b class="n">1</b>Su <b>correo</b> y su <b>INE</b> · sin pago ni compromiso</div><div><b class="n">2</b>Correo <b>"Asegura hoy la paz del mañana"</b> de ABRAHAM CUTIPA QUENAYA</div><div><b class="n">3</b>Firma <b>en línea</b> hoy o <b>presencial</b> mañana en Nogalar, 9:00–16:00</div></div></div>
<div class="foot"><div><div class="n">Abraham Cutipa</div><div class="r">Asesor Certificado de Previsión Familiar · Grupo Gayosso · Monterrey</div></div><div class="w">WhatsApp 81 1627 6206</div></div>
<div class="fine">Imágenes representativas; modelos sujetos a disponibilidad (misma especie y calidad o superior). Cotizador Gayosso, Marianas Nogalar (MIN1/FCN1): 827294 ×2 + nicho 827302 (zona mausoleo, piso 5, nivel superior), promoción 30%, fecha de precio 30/12/2026; con enganche la suma de pagos varía unos pesos por redondeo. Si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia. Nicho: cuota anual de mantenimiento y conservación aparte.</div>
</div></body></html>'''
open('premier_ataudes_nicho_debito_30dic.html','w').write(H)
