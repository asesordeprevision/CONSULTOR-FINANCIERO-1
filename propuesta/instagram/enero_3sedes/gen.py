# Enero 2027: 3 posts por semana (Nogalar mar · Capillas Marianas mié · Jardines del Descanso vie), carruseles 1080x1350 SIN precios
# Uso: python3 gen.py && for f in */s*.html; do node ../../render.js $PWD/$f $PWD/${f%.html}.png 1080 1350; done
import os, re
exec(open('../conozca_nogalar/gen.py').read().split('S = [')[0].split("BAND =")[0])  # reutiliza CSS
CSS += "\n.n{display:none}"
FOT = {'N':'../../../fotos_nogalar/','M':'../../../fotos_marianas/','J':'../../../fotos_jardines/'}
LAB = {'N':'Capillas Marianas<br>Nogalar','M':'Capillas<br>Marianas','J':'Jardines del<br>Descanso'}
def band(k): return f"""<div class="band"><div class="a">ABRAHAM CUTIPA<span>Especialista en Previsión Familiar · Grupo Gayosso</span></div>
<div class="w"><span>WHATSAPP</span>81 1627 6206</div><div class="r"><img src="../logo_g_blanco.png">{LAB[k]}</div></div>"""
def steps(a,b,c): return f"""<div class="steps"><div class="step"><i>1</i><div>{a}</div></div><div class="step"><i>2</i><div>{b}</div></div><div class="step"><i>3</i><div>{c}</div></div></div>"""
CTA = {
 'N':('abraham_fachada_cielo.jpg','35% center',"""<span class="tag">SAN NICOLÁS</span><h1>Conózcala <b>conmigo</b></h1><p>Av. Nogalar Sur 420 A, San Nicolás de los Garza.</p>"""+steps("<b>Folio</b> con correo e INE, sin pago ni compromiso.","<b>Cita</b> confirmada por WhatsApp.","<b>Recorrido</b> personal y todas sus dudas resueltas.")),
 'M':('abraham_sala_velacion.jpg','85% 30%',"""<span class="tag">SAN PEDRO</span><h1>Le muestro <b>Capillas Marianas</b></h1><p>Av. Lázaro Cárdenas 1005 Pte., Loma Larga, San Pedro Garza García.</p>"""+steps("Escríbame por <b>WhatsApp</b>.","Agendamos su <b>visita con cita</b>.","Recorrido por salas, capilla y <b>mausoleo</b>.")),
 'J':('abraham_capillas_privadas.jpg','78% 15%',"""<span class="tag">MONTERREY</span><h1>Recorra <b>Jardines del Descanso</b></h1><p>Cementerio Grupo Gayosso · Col. La Estanzuela, Monterrey, al pie de la sierra.</p>"""+steps("Escríbame por <b>WhatsApp</b>.","Agendamos su <b>recorrido</b>.","Le explico cada opción <b>antes de decidir</b>.")),
}
P = [
 ('2027-01-06','N','n1',[('fachada_patio_letras_gayosso.jpg','center',"<span class='tag'>NUEVA SEDE</span><h1>La nueva <b>Capillas Marianas Nogalar</b></h1><p>Grupo Gayosso llega a San Nicolás con casa funeraria y mausoleo propios.</p>"),
   ('recepcion_logo_g.jpg','center',"<h1>Recibimiento <b>con calma</b></h1><p>En la noche más difícil, la familia necesita a alguien que ya sabe qué hacer. Para eso existe un plan.</p>"),
   ('capilla_ecumenica_mural_dorado.jpg','center',"<h1>Capilla <b>ecuménica</b></h1><p>Abierta a todas las familias, sea cual sea su creencia.</p>")]),
 ('2027-01-13','N','n2',[('nichos_ventanal_sierra.jpg','center',"<span class='tag'>MAUSOLEO</span><h1>Un nicho con <b>luz natural</b> y vista a la sierra</h1>"),
   ('nichos_columna_madera_cristal.jpg','center',"<h1>Para <b>2, 4 u 8 urnas</b></h1><p>Nicho chico, grande o familiar, en nivel superior, medio o inferior.</p>"),
   ('nichos_sala_olivo.jpg','center',"<h1>Un lugar <b>para volver</b></h1><p>Perpetuidad: al liquidar recibe el título de derecho de uso con su ubicación.</p>")]),
 ('2027-01-20','N','n3',[('sala_amplia_olivo.jpg','center',"<span class='tag'>SALAS</span><h1>Salas para que la familia <b>descanse</b></h1>"),
   ('sala_catafalco_helechos_2.jpg','center',"<h1>Velación <b>serena y digna</b></h1><p>Madera, mármol y vegetación natural. Capacidad de 20, 40 o 60 personas según su plan.</p>"),
   ('cafeteria_barra.jpg','center',"<h1>Cafetería <b>incluida</b></h1><p>Los tres planes incluyen cafetería básica durante la velación.</p>")]),
 ('2027-01-27','N','n4',[('torre_letrero_capillas_marianas_snn.jpg','center',"<span class='tag'>PREVISIÓN</span><h1>Elegir hoy es <b>quitarle esa carga</b> a sus hijos</h1>"),
   ('capilla_ecumenica_bancas_techo.jpg','center',"<h1><b>Inhumación o cremación</b>, se decide después</h1><p>Los planes son ambivalentes: la familia elige al momento, sin pagar más.</p>"),
   ('pasillo_olivo_luz.jpg','center',"<h1>Precio <b>congelado</b></h1><p>Lo que contrata hoy no sube, y es 100% transferible a quien usted designe.</p>")]),
 ('2027-01-07','M','m1',[('fachada_noche_torre_1005.jpg','center',"<span class='tag'>LÁZARO CÁRDENAS</span><h1><b>Capillas Marianas</b>, San Pedro</h1><p>La casa funeraria de Grupo Gayosso en Lázaro Cárdenas 1005.</p>"),
   ('lobby_celebra_honra_recuerda.jpg','center',"<h1>Celebrar, honrar, <b>recordar</b></h1><p>Cada despedida es distinta: el plan se adapta a su familia.</p>"),
   ('sala_velacion_sillones.jpg','center',"<h1>Salas de velación <b>en varios pisos</b></h1><p>Las salas Premier están en el 4º y 5º piso, para 60 personas.</p>")]),
 ('2027-01-14','M','m2',[('nichos_pasillo_cristal.jpg','center',"<span class='tag'>MAUSOLEO</span><h1>Mausoleo <b>Capillas Marianas</b></h1>"),
   ('nichos_curvos_madera.jpg','center',"<h1>Zona <b>Premier</b> y zona <b>Capilla</b></h1><p>Premier en la planta alta; Capilla en planta baja, junto a la capilla ecuménica.</p>"),
   ('sala_estar_nichos_ovalo.jpg','center',"<h1>El nivel <b>sí importa</b></h1><p>El nivel medio queda a la altura de la vista; el superior es el más accesible.</p>")]),
 ('2027-01-21','M','m3',[('fachada_noche_letrero.jpg','center',"<span class='tag'>3 CATEGORÍAS</span><h1>Esencial, Universal o Premier: <b>la diferencia real</b></h1>"),
   ('capilla_ecumenica_cruz.jpg','center',"<h1>Sala para <b>20, 40 o 60</b> personas</h1><p>Esencial y Universal: Sala Estándar. Premier: Sala Premier, ataúd y urna de lujo y copia del acta.</p>"),
   ('modulo_gayosso_prevision.jpg','center',"<h1>Solo Premier es <b>Multiplaza</b></h1><p>Se usa en agencias Gayosso de su categoría o inferior en el país.</p>")]),
 ('2027-01-28','M','m4',[('nichos_madera_disponibles.jpg','center',"<span class='tag'>ANTES DE FIRMAR</span><h1>Lo que <b>realmente compra</b> con un nicho</h1>"),
   ('nichos_vacios_cristal.jpg','center',"<h1>Perpetuidad <b>con título</b></h1><p>Al liquidar, Gayosso emite su constancia de pago total y el título de derecho de uso.</p>"),
   ('nichos_columna_madera.jpg','center',"<h1>Cuota anual: <b>dígala completa</b></h1><p>Mantenimiento y conservación se pagan cada año desde los 6 meses o el primer uso. Al corriente, el lugar es suyo para siempre.</p>")]),
 ('2027-01-09','J','j1',[('jardines_privados_terracota_andador.jpg','center',"<span class='tag'>JARDÍN PRIVADO</span><h1>Un lugar <b>propio</b> para su familia</h1><p>Cementerio Jardines del Descanso, Monterrey.</p>"),
   ('jardines_privados_sierra.jpg','center',"<h1><b>4 gavetas y 4 osarios</b></h1><p>Bajo piso, en un terreno de 2.24 × 2.94 m, a perpetuidad.</p>"),
   ('jardines_privados_panoramica.jpg','center',"<h1>Toda la familia <b>en un mismo lugar</b></h1><p>Un solo espacio para reunirse, en lugar de buscar lugares separados.</p>")]),
 ('2027-01-16','J','j2',[('jardin_privado_frente.jpg','center',"<span class='tag'>QUÉ INCLUYE</span><h1>Lo que trae un <b>jardín privado</b></h1>"),
   ('jardin_privado_construccion_4gav_4os.jpg','center',"<h1>Construcción <b>incluida</b></h1><p>Gavetas, osarios y repisón de concreto, con muros de ladrillo.</p>"),
   ('jardines_privados_hileras.jpg','center',"<h1><b>4 servicios de inhumación</b></h1><p>Con preparación del lote, toldo, sillería, descensor y ceremonia.</p>")]),
 ('2027-01-23','J','j3',[('jardines_privados_andador_arboles.jpg','center',"<span class='tag'>PERPETUIDAD</span><h1>Lo que nadie le explica de un <b>jardín privado</b></h1>"),
   ('jardines_privados_sierra_andador.jpg','center',"<h1>Se usa <b>al 100% pagado</b></h1><p>Por eso conviene contratarlo con tiempo, no en la urgencia.</p>"),
   ('jardines_privados_panoramica_2.jpg','center',"<h1>Mantenimiento <b>anual</b></h1><p>Tener la cuota al corriente es lo que protege la perpetuidad de su lugar.</p>")]),
 ('2027-01-30','J','j4',[('capillas_cupula_jardin.jpg','center',"<span class='tag'>OPCIONES</span><h1>Más que jardines: <b>capillas, gavetas y nichos</b></h1>"),
   ('gavetas_murales_muro.jpg','center',"<h1>Gaveta mural <b>para 1</b></h1><p>Para una persona. Si son 4, el jardín privado sale mejor por lugar.</p>"),
   ('capillas_privadas_fila.jpg','center',"<h1>Capillas <b>privadas</b></h1><p>Construcción cerrada para 6 gavetas y 6 osarios.</p>")]),
]
def page(k,foto,pos,body,i,n):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url('{FOT[k]}{foto}');--p:{pos}"></div><div class="sh"></div>
<div class="top"><img src="../logo_pf_blanco.png"></div><div class="c">{body}</div>{band(k)}</body></html>"""
for fecha,k,d,sl in P:
    os.makedirs(d,exist_ok=True)
    for i,(f,p,b) in enumerate(sl+[CTA[k]],1):
        assert os.path.exists(os.path.join(d,FOT[k]+f)), f
        open(f'{d}/s{i}.html','w').write(page(k,f,p,b,i,4))
print(len(P))
