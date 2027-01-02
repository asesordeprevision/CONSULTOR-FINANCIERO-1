# Consultor Financiero — memoria de campañas Meta Ads

Cuenta publicitaria principal: `789501147519125` (negocio "Abraham Cutipa - Asesor Financiero", MXN).
La cuenta `1779143873445450` ("Consultor Financiero" / Previsión Familiar) aún no está habilitada para Ads MCP.
Mercado: previsión funeraria / previsión familiar en Nuevo León (Monterrey y área metropolitana).

## Alcance de este proyecto (regla del usuario 2026-11-10)

Aquí SOLO se trabaja Previsión Gayosso (campaña CALIENTE `120257101274740768` y futuras de previsión/propiedad). Las campañas de créditos IMSS Ley 73 y "Primeras Ventas por WhatsApp con Fotos" (`120257509932420768`) se manejan en otro lado: no reportarlas ni proponer cambios sobre ellas aquí.

## Reglas de segmentación para TODA campaña nueva (o al editar una existente)

Origen: 2026-10-06 llegaron conversaciones de WhatsApp con números extranjeros aunque el 100% de la entrega fue en MX.

- Tipos de ubicación: solo `home` y `frequently_in`. **Nunca** `recent` (atrae viajeros, transportistas y gente de paso por Monterrey).
- Ubicaciones (placements) manuales, sin Audience Network:
  - publisher_platforms: facebook, instagram, whatsapp
  - facebook_positions: feed, story, facebook_reels, marketplace, profile_feed, instream_video (sin `search` ni `notification`)
  - instagram_positions: stream, story, reels, explore_home, profile_feed
  - whatsapp_positions: status
- Advantage+ audience puede quedar activo, pero con expansión geográfica apagada (`individual_setting.geo = 0`).
- Edad para previsión: 25–65.
- Mantener exclusión de la audiencia "Retargeting Nogalar - Interaccion Pagina 365d" (`120255465505980768`) en campañas de captación en frío. OJO: esa audiencia son los que interactuaron con la página de previsión (`826648143857806`); excluirla solo tiene sentido si existe una campaña de retargeting que SÍ la incluya.
- Audiencias calientes disponibles: "Público Unificado - Engagers Página Gayosso (365d)" (`120255894808770768`), "AUD_NL_FanPageUnificada_365d" (`120256036448630768`), "Video Engagement - Reel Creditos Pensionados" (`120255905930770768`). Excluir siempre "[DB][Lista de Clientes]" (`120256226767570768`).
- El lookalike de la lista de clientes (`120256297242750768`) está creado sobre US, no MX: no usarlo; recrear en MX.

## Aprendizajes de rendimiento (previsión, 90 días al 2026-10-16)

- Mejor creativo histórico: "WhatsApp - Fin de Año 2026" (creative `29021759714084558`), $16.35 por conversación.
- Por ubicación: Historias de Facebook ~$11, Marketplace ~$17, Feed de Facebook ~$35, Reels de Facebook $43–139, Instagram casi sin conversiones. Priorizar Feed + Historias + Marketplace de FB; Reels e Instagram solo con creativo vertical propio.
- Por edad: 65+ es el segmento más barato (~$17); mujeres 35–54 el más caro ($53–59). Hombres más baratos que mujeres en todas las edades.
- La tasa clic→conversación de ~17–20% es la base histórica de la cuenta, no una falla nueva.
- Oportunidad cruzada: leads de créditos para pensionados/jubilados son prospectos naturales de previsión.

## Preferencias del cliente

- NO mencionar "Día de Muertos" en textos, títulos ni descripciones de anuncios.

## Propuestas de cierre por WhatsApp (formato estándar aprobado 2026-10-20)

Cuando el cliente comparta cotizaciones del "Cotizador GG" y pida una propuesta/presentación, usar SIEMPRE este formato (nivel ejecutivo).

Reglas de cálculo y contenido:
- VERIFICACIÓN DE SEDE (obligatoria en CADA cotización que comparta el usuario, regla 2026-11-06): cruzar la oficina ("Oficina PR") y las claves de producto con la tabla de claves. NOGALAR = oficinas [FCN1] Fun. Cap. Nogalar / [MIN1] Maus. Nogalar; servicios Esencial 827291, Universal 827292, Premier 827294; nichos 8273xx (Maus. Nogalar). CAPILLAS MARIANAS = oficinas [GCM8] Funeraria Capillas Marianas / [MC26] Mausoleo Capilla Marianas; servicios Esencial 826882, Universal 826885, Premier 826890; nichos 82xxxx de GG34. Según el resultado: poner en imagen y texto la sede y dirección correctas (Nogalar: Av. Nogalar Sur 420 A, San Nicolás de los Garza; Marianas: Av. Lázaro Cárdenas 1005 Pte., Loma Larga, San Pedro); aplicar la oferta Buen Fin de nichos SOLO si es Nogalar; y avisar al usuario al inicio de la respuesta ("Cotización de NOGALAR/CAPILLAS MARIANAS (oficina X, clave Y)"). Si hay claves mezcladas (servicio de una sede y nicho de otra) o la oficina no coincide con la clave, señalarlo antes de armar la propuesta.
- El usuario manda dos capturas: la de promoción y la de PRECIO DE LISTA (normalmente condición `M036`, 36 M ENG. DIFERIDO). Todo ahorro se calcula contra el precio de lista, no contra el tachado del cotizador. Si los plazos difieren (p. ej. lista 36 vs promo 48), etiquetar cada mensualidad con su plazo y advertir al usuario que el tachado del sistema no coincide con la lista.
- Condición `D0xx` = pago con tarjeta de crédito, SIN enganche: solo se carga la primera mensualidad al formalizar.
- Condición `DD36` = 36 meses domiciliado a tarjeta de DÉBITO. `P001` = contado en una sola exhibición. Ya NO existe talonario. El enganche (15/20%) SÍ existe pero es OPCIONAL: no se requiere; solo se usa si el cliente decide ponerlo (baja la mensualidad). Presentar siempre "sin enganche requerido".
- Esencial Pro: débito máximo 36 meses. 1 SERVICIO Esencial Pro: NO hay 48 meses (plazo máximo 36, crédito o débito) — corrección del usuario 2026-11-29. Los 48 meses solo aplican a paquetes de Esencial (2 servicios, 2 servicios + nicho).
- Además del texto, se puede entregar una imagen de propuesta (1080x1350) con logo Grupo Gayosso, opciones de pago en tarjetas, obsequio, vigencia, apartado y datos de Abraham (WhatsApp 81 1627 6206), con nota al pie de costos no incluidos. Es propuesta del asesor, NUNCA una imitación de captura del Cotizador.
- Flujo de cierre: tras el apartado, Gayosso envía al cliente un correo ("Asegura hoy la paz del mañana") con botón "Ver mi cotización"; el cliente la revisa y FIRMA ELECTRÓNICAMENTE (válido por contrato, cláusula de contratación por medios electrónicos). El WhatsApp puente es opcional (el usuario prefiere no usarlo por ahora); los datos del correo van en el paso 2 de la imagen de propuesta. El correo llega firmado por "ABRAHAM CUTIPA QUENAYA" desde asesor129381@asesoresgg.com (tutea al cliente, no trae WhatsApp ni fecha límite): en la imagen se indica remitente y asunto para que lo encuentre y no lo confunda con spam.
- Apartado: solo correo electrónico activo + INE → se genera folio de contratación que respeta precio y regalo hasta la fecha límite. "No implica pago ni compromiso hoy."
- Obsequio: Certificado Vacacional POR CONTRATO (2 contratos = 2 certificados). Validado 2026-11-03 en la liga oficial del convenio (https://que-es.royal-holiday.com/gayosso/): es de *Royal Holiday*, 4 días / 3 noches TODO INCLUIDO, 2 adultos + 2 menores (hasta 6 años), seguro de asistencia de viaje; destinos Cozumel, Puerto Vallarta, Cancún, Acapulco, Ixtapa y Huatulco. *Tarifa regular $24,995* (usar esta cifra, no $24,999). NO es gratis: cuota de reservación desde $3,999 (Park Royal Beach Acapulco, Cancún, Huatulco, Ixtapa) y desde $8,499 (Grand Park Royal Cozumel y Puerto Vallarta). Requisitos: solo titular del contrato Gayosso; pareja/cónyuges de 30 a 60 años con ingreso mensual mancomunado mínimo de $50,000 (si no cumple, cobran tarifa regular); una vez por familia; no aplica a socios Royal Holiday ni a quien ya usó otra promoción RH; ID oficial + tarjeta de crédito al registrarse; reservar dentro de 3 meses y viajar dentro de 6 meses desde la entrega; reservaciones hasta el 31-dic-2026; sin reembolso; reservas al 800 711 1515. Escasez real: "válido para las primeras reservaciones disponibles" / sujeto a disponibilidad. En imágenes y textos mencionar siempre la cuota de reservación "desde $3,999" para no presentarlo como gratis.
- Promoción 2+1 con más de 3 servicios: se hacen contratos separados de 3 servicios cada uno; mostrar mensualidad por contrato y pago mensual total.
- Fecha límite y cifras vigentes: ver "VIGENTE AL 1-ENE-2027" al final (las de oct–nov 2026 están en propuesta/historial_2026.md).
- Incluir: ahorro $ y %, mensualidad de lista vs promoción, equivalente diario, precio congelado, beneficio total (ahorro + $24,999).
- Categorías Gayosso: PREMIER PRO, UNIVERSAL PRO y ESENCIAL PRO. Las tres son AMBIVALENTES = el usuario elige al momento entre paquete de INHUMACIÓN o de CREMACIÓN. Solo PREMIER PRO es MULTIPLAZA (se redime en cualquier agencia Gayosso del país sin costo adicional); Universal y Esencial son LOCALES (cambiar de agencia cuesta ~20% del precio de contado del paquete en la nueva agencia).
- OJO: "Ambivalente" NO significa "lo usa quien lo necesite primero" (error en propuestas anteriores al 2026-10-23).
- No inventar coberturas, intereses ni datos que no estén en la cotización; al final listar al usuario los puntos a confirmar.
- Nunca mencionar "Día de Muertos". Formato WhatsApp (*negritas* con un asterisco, ~tachado~), dentro de bloque de código para copiar. Si NO se conoce el nombre del cliente, NO usar [NOMBRE] ni "Estimado(a)": abrir con "¡Hola, buen día! 🕊️" y cerrar pidiendo el nombre ("¿Me comparte su nombre para generar su folio a su nombre?"); texto listo para enviar sin editar. Trato de "usted".
- Nunca pedir datos de tarjeta por WhatsApp.
- REGLA DE CONTADO DIFERIDO (dato del usuario 2026-11-14): el cliente puede CONTRATAR pagando solo 1 mensualidad y tiene 55 DÍAS para liquidar; se le RESPETA EL PRECIO DE CONTADO (P001). Usarla cuando el cliente quiere el precio de contado pero no tiene el dinero hoy ("lo liquido en diciembre", "cuando me paguen el aguinaldo"). Firmar DENTRO de la vigencia de la promoción y calcular la fecha límite = firma + 55 días (firma 14-nov → 8-ene). Monto exacto de esa 1ª mensualidad: confirmar en Cotizador/oficina antes de prometer cifra. Junto con P003 (tres exhibiciones al precio de contado) es la alternativa para quien pregunta por "2 pagos" o "12 meses".
- Liga de validación de asesor (página "Identidad Validada" de Grupo Gayosso, con foto, zona Monterrey y correo de reporte asesoresgayosso@gayosso.com): https://gayossocatrinas.com/951848-2/ . Incluirla en TODOS los textos de propuesta, cierre y solicitud de información, antes de la pregunta de cierre: "✅ Puede validar mi registro como asesor oficial aquí: 👉 [liga]". En el mensaje donde se piden correo e INE, repetirla ("Antes de compartirme su INE, puede validar que soy asesor oficial aquí"). La página muestra el nombre como "CUITPA" (error de captura de Gayosso): si el cliente pregunta, es la misma persona.
- Cliente que quiere SOLO servicio funerario (inhumación, sin cremación): presentar "🎁 DE OBSEQUIO: PLAN AMBIVALENTE · 2 EN 1" = contrata inhumación y sin pagar más se lleva la opción de cremación (urna de madera + ataúd de presentación); "2 opciones al precio de 1". Usar "2 en 1", NUNCA "2x1" (sugiere dos servicios). Letra pequeña: si se elige cremación, Gayosso informa si el ataúd aplica o hay diferencia de precio. Modelo aprobado 2026-11-03 con Esencial Pro 1 servicio (lista $48,300; TDC 36 $1,111.79; enganche 15% $5,542.43 + $897.87; enganche 20% $7,389.90 + $842.45; precio con enganche $36,949.50).

Plantilla:

```
Estimado(a) *[NOMBRE]*, buen día.

Le saluda Abraham Cutipa, Asesor Certificado de Previsión Familiar de *Grupo Gayosso*. Conforme a lo que platicamos, le comparto la propuesta que mejor se ajusta a lo que busca: *[NECESIDAD DEL CLIENTE]*.

━━━━━━━━━━━━━━━
*PROPUESTA: [PRODUCTO]*
━━━━━━━━━━━━━━━

*¿Por qué [PRODUCTO]?*
[1–2 líneas de por qué encaja con la necesidad]

*Incluye:*
▪️ [concepto 1 de la cotización]
▪️ Paquete *Ambivalente*: al momento se elige inhumación o cremación
▪️ (Solo Premier Pro) Paquete *Multiplaza*: válido en cualquier agencia Gayosso del país
▪️ [...]

━━━━━━━━━━━━━━━
*INVERSIÓN*
━━━━━━━━━━━━━━━

Precio de lista: ~$[LISTA]~
*Precio con promoción: $[PROMO]*
✅ *Ahorro: $[AHORRO] ([%]%)*

*Plan de pagos: [N] mensualidades fijas con tarjeta de crédito, sin enganche*
Mensualidad de lista: ~$[MENS_LISTA]~
*Mensualidad con promoción: $[MENS_PROMO]*
✅ *$[DIF] menos cada mes[, en el mismo plazo]*

Equivale a *$[DIARIO] pesos diarios* para que su familia no tenga que tomar decisiones ni desembolsar en el momento más difícil.

🔒 *Precio congelado durante los [N] meses*, protegido de cualquier aumento futuro.

━━━━━━━━━━━━━━━
*BENEFICIO ADICIONAL*
━━━━━━━━━━━━━━━

🎁 *Certificado Vacacional de obsequio con valor de $24,999*

*Beneficio total a su favor:*
Ahorro vs. precio de lista: $[AHORRO]
Certificado vacacional: $24,999.00
*Total: $[AHORRO + 24,999]*

━━━━━━━━━━━━━━━
*VIGENCIA Y SIGUIENTE PASO*
━━━━━━━━━━━━━━━

⏰ Esta promoción tiene vigencia *únicamente hasta el [FECHA LÍMITE]*. Después aplica precio de lista.

Para reservarla a su nombre solo requiero:
1. *Correo electrónico* activo
2. *INE*

Con ello genero su *folio de contratación*, que le garantiza este precio y el certificado vacacional hasta el [FECHA LÍMITE]. *No implica pago ni compromiso hoy.*

Al formalizar, únicamente se carga la *primera mensualidad de $[MENS_PROMO]*.

¿Le parece bien si le genero su folio hoy mismo? Quedo a sus órdenes para cualquier duda. 🕊️

*Abraham Cutipa*
Asesor Certificado de Previsión Familiar
Grupo Gayosso · Monterrey
```

Variantes: con varias opciones (p. ej. mensualidades vs contado) usar bloques "OPCIÓN 1 / OPCIÓN 2" dentro de INVERSIÓN y cerrar con "¿Cuál opción le acomoda mejor?". Con paquete "2 + 1 de obsequio", agregar la línea "Paga menos de lo que cuestan solo [X] a precio de lista: [Y] le sale de obsequio".

## Qué incluye / no incluye (tabla oficial Protección Familiar Gayosso, Agencia A Monterrey) y salas en los formatos

Usar SIEMPRE en imágenes y textos de propuesta (columna lateral "¿Qué incluye? / ¿Qué NO incluye?" aprobada 2026-10-28):
- Las 3 categorías incluyen: asesoría en trámites; traslado a la funeraria y al cementerio/panteón/crematorio (área conurbada); embalsamamiento; arreglo estético básico (aseo, vestido, maquillaje); cafetería básica; ataúd para inhumación; URNA para cremación; ataúd de uso para presentación (velación si elige cremación); Ambivalente; 100% transferible (usuarios designables sin costo; ceder el contrato completo cuesta 10%).
- Premier Pro: ataúd de lujo metal o madera cat. Premier; urna de lujo madera cat. Premier; ataúd de lujo de presentación; *Sala de velación Premier 24 h, 60 personas sentadas*; Multiplaza (agencias del mismo tipo o inferior, no superior); 1 copia del acta de defunción PLUS.
- Universal Pro: ataúd metal o madera cat. Universal; urna de madera cat. Universal; *Sala de velación Estándar 24 h, 40 personas sentadas*. Sin Multiplaza ni acta.
- Esencial Pro: ataúd de metal cat. Esencial; urna de madera (la tabla dice "de lujo cat. Premiere", probable error: poner solo "urna de madera"); *Sala de velación Estándar 24 h, 20 personas sentadas*. Sin Multiplaza ni acta.
- NO incluye (las 3): recuperación en hospitales/instituciones; trámites (certificado médico, CODE); apostillados y embajada; traslados foráneos; embalsamamiento clínico; sacerdote y oficios religiosos; oratorio; esquela y flores; transporte de acompañantes; traslados foráneos a destino final; derechos de inhumación; gestión del acta de defunción; maniobras de nicho y de destape.
- No poner en las imágenes el teléfono 800 de Gayosso ni "atención 24/7" como recuadro (pedido del usuario 2026-10-28).
- Salas en los formatos (Capillas Marianas): en propuestas Premier escribir "Sala Premier 24 h para 60 personas · salas Premier y Magna (5º piso), Lourdes y Fátima (4º piso) en Capillas Marianas". En Universal/Esencial escribir la capacidad (40 / 20 personas) y NO nombrar sala hasta que el usuario confirme cuáles de Mausoleo A, Mausoleo B, Esperanza y Piedad corresponden a cada categoría.

## Lo que el cliente DEBE saber al contratar (material oficial Gayosso / Universidad Gayosso, compartido 2026-11-14)

Usar en cierres, bienvenida post-venta y cuando pregunten "¿qué no incluye?" o "¿qué hago si fallece alguien?". Explicarlo ANTES de la firma para evitar cancelaciones en los 5 días hábiles.
- Incluyen los paquetes (las 3 categorías): asesoría en trámites, traslado local, embalsamamiento, arreglo estético, ataúd/ataúd de uso, sala de velación, cafetería básica, traslado al destino final (local), urna de cenizas. Características: Ambivalencia, Multiplaza (según categoría: solo Premier), copia de acta de defunción (solo Premier Pro).
- ¡Importante! (frase oficial): "Se proporciona asesoría en trámites gubernamentales, pero la responsabilidad de gestión y el pago recae en el cliente."
- NO incluyen (ficha Universidad Gayosso): embalsamamiento clínico; oficios religiosos, música y florería; permiso de salubridad; registro civil; trámites de inhumación/cremación; traslado foráneo; trámites ante la embajada.
- NO incluye (ficha Capillas Marianas): flores, sacerdote, coro, oratorio, pago de acta de defunción, destapes. "Los puntos anteriores se tramitan con Consejeros familiares" (se contratan aparte al momento del servicio).
- Para reportar un fallecimiento: *247 desde el celular (Emergencia Gayosso, "sabemos que cada segundo cuenta"), 800 429 6776 (800 GAYOSSO) o 800 716 1616.
- Datos/documentos necesarios para el trámite: nombre del titular del contrato; nombre de la persona fallecida; certificado de defunción; identificación oficial vigente de la persona fallecida (INE o pasaporte); acta de nacimiento; acta de matrimonio; lugar de descanso (destino final: cementerio, nicho, cremación); ropa para la velación; foto para la velación.
- Uso: en el mensaje de bienvenida tras la firma, mandar el *247 + lista de documentos ("guárdelo junto a su contrato y compártalo con sus beneficiarios"). En imágenes de propuesta NO poner los 800 (regla 2026-10-28); el *247 y la lista van en mensajes post-venta. Diferenciar con honestidad: lo que no incluye se paga aparte, pero el consejero familiar lo gestiona en el momento, la familia no anda buscando proveedores.

## Material de marca y beneficios (compartido 2026-11-14)

- Archivos en repo `propuesta/`: `logo_G_hd.jpg` (G con marco dorado, alta resolución), `gayosso_contigo.jpg` y `gayosso_med.jpg` (láminas oficiales), `logo_prevision_funeraria.jpg` (logo "Previsión Funeraria Gayosso" 2000×2000), `foto_nichos_capilla.jpg` (foto real: capilla ecuménica con bancas y atril abajo, nichos de cristal en planta baja y doble altura con nichos de madera en el mezzanine; por la distribución corresponde a Mausoleo Capillas Marianas, zonas Capilla/Premier: CONFIRMAR sede antes de rotularla), `ficha_jardin_privado_mty.jpg` (ficha oficial Monterrey).
- Jardín privado (ficha oficial Monterrey, Protección Familiar): 2.24 m de ancho × 2.94 m de largo; superficie de desplante 7.65 m² (el catálogo decía 7.99 m²: usar 7.65 de la ficha local); 4 gavetas / 4 osarios; tapas superiores de concreto; acabado superior pasto y/o grava (según zona); pisos de concreto; muros de ladrillo rojo recocido multiperforado; repisón de concreto sobre bardas y columnas. "Imagen representativa, el producto final puede variar".
- *Gayosso MED* (presentación oficial): servicio médico digital GRATUITO EL PRIMER AÑO; telemedicina ilimitada 24/7 (médico general, psicología, nutrición, pediatría); segunda opinión médica internacional; ambulancia sin costo (anual); descuentos en hospitales, farmacias y laboratorios; TRANSFERIBLE a familiares directos. Argumento: "su plan de previsión también cuida a su familia en vida". En nicho solo el Cotizador lo cobra aparte ($1,455): no prometerlo gratis ahí.
- *Gayosso Contigo* (presentación oficial): plataforma GRATUITA con más de 14,000 descuentos y beneficios (actualiza el "+1,500 aliados" anterior), app iOS/Play Store y web; "más que una cuponera: sistema electrónico de beneficios". Usar en bienvenida post-venta.
- No guardar en este repo (público): esquema de sueldo/comisiones ni prestaciones de empleado (el usuario compartió ambos el 2026-11-14; se leyeron pero no se registran).

## Fichas imprimibles por categoría (2026-11-14)

`propuesta/ficha_esencial_pro`, `ficha_universal_pro`, `ficha_premier_pro` (.html/.png/.pdf, horizontal 1600×1130 a 2x, PDF carta horizontal): misma presentación oficial "Monterrey · Protección Familiar" SIN datos de cotización, con precio de lista del Cotizador (Esencial $48,300.00; Universal $62,300.01; Premier $82,300.01; las láminas viejas decían $61,820 / $86,405 / $114,280: no usar), asesor + WhatsApp y direcciones de Capillas Marianas y Marianas Nogalar. Render: script con deviceScaleFactor 2 + page.pdf (no usa render.js). Fotos recortadas en `propuesta/ataudes/`.
Ataúdes y urnas por categoría (láminas oficiales Monterrey): Esencial: inhumación *Iter Pax*, cremación (presentación) *Renasce Cr*, urna *Oblatio*. Universal: inhumación *Legatum* y *Stella*, cremación *Requiem Cr* y *Lucendi Cr*, urna *Aural*. Premier: inhumación *Celesti* y *Eternus*, cremación *Aztran Cr* y *Sacrum Cr*, urna *Pacis*. Cafetería básica (autoservicio): café americano, vasos, vaso desechable para agua, azúcar, sustituto de crema, popotillo, servilleta.

## Direcciones Gayosso Monterrey y cobertura nacional (usar en propuestas cuando se requiera)

- *Capillas Marianas* (agencia GCM8, Agencia A): Av. Lázaro Cárdenas No. 1005 Pte., Col. Loma Larga, San Pedro Garza García, N.L. (la presentación oficial de Gayosso usa C.P. 64710; antes teníamos 66220: usar 64710).
- *Capillas Marianas Nogalar* ("Marianas Nogalar", nueva casa funeraria, APERTURA DICIEMBRE 2026; ya se puede visitar con el asesor). Dirección OFICIAL (presentación Gayosso 2026-11-06): *Av. Nogalar Sur 420 A, San Nicolás de los Garza, C.P. 66484, N.L.* UBICACIÓN EXACTA (pin del usuario 2026-11-11): 25°43'04.5"N 100°17'11.7"W = 25.7179279, -100.2865906; liga para clientes: https://www.google.com/maps?q=25.7179279,-100.2865906 (usar SIEMPRE esta en vez de búsquedas por dirección). Referencias: a un lado AutoZone, enfrente Banco BanRegio; sobre Av. Nogalar Sur entre Privada San Francisco y Futuro Nogalar, ~300 m de la gasolinera Mobil (esq. Av. Diego Díaz de Berlanga). Imagen de ubicación con QR: propuesta/ubicacion_nogalar.html. VISITAS solo con folio apartado y en el horario de la cita (diciembre: L–V 9:00–16:00, sáb 9:00–13:00; confirmar 2027). Argumento en visitas: conocer las dos instalaciones (Capillas Marianas y la nueva Nogalar).
- *Cementerio Jardines del Descanso* (oficina CJ04): Calle de la Meza No. 7650, Col. La Estanzuela, C.P. 64988, Monterrey, N.L. Tel. (81) 8317 8505, abierto todos los días de 5:00 a 18:00.
- *Oficinas administrativas*: Aramberri No. 1115 Ote., esq. Diego de Montemayor, Col. Centro, Monterrey, N.L. Tel. (81) 8173 5469. L–V 9:00–13:00 y 15:00–18:00; sábados 9:00–13:00.
- *Oficinas telemarketing*: Hidalgo #1911, Col. Obispado, entre Verlaine y Baudelaire.
- *Reportar fallecimiento*: *247 (línea de emergencia funeraria, consejeros 24 h). Documentos para solicitar el servicio: contrato; certificado médico de defunción; identificación oficial vigente del fallecido (INE, pasaporte o cédula); acta de nacimiento; acta de matrimonio. (Usar en mensajes post-venta/bienvenida, no en las imágenes de propuesta.)
- *Cobertura nacional Gayosso*: 13 estados, 24 agencias, 23 cementerios, 17 mausoleos (Baja California, Durango, Coahuila, Nuevo León, Tamaulipas, Aguascalientes, Guanajuato, Guadalajara/Jalisco, Estado de México, Michoacán, Guerrero, CDMX, Morelos). Nuevo León: 2 agencias, 1 cementerio, 1 mausoleo.
- *Premier Pro Multiplaza*: se redime en agencias Gayosso del MISMO CLUSTER O INFERIOR (Monterrey = Agencia A → vale en agencias A, B y C; NO en las AA de CDMX: Félix Cuevas y Lomas Memorial). Argumento correcto: "válido en agencias Gayosso de todo el país de su categoría o inferior" (no decir "las 24 agencias"). Ver tabla de clusters del 2026-12-03. Universal y Esencial: solo su plaza.

## Capillas Marianas — salas

- Salas PREMIER PRO (Sala Premier, 60 personas): *Premier* (5º piso), *Magna* (5º piso), *Lourdes* (4º piso), *Fátima* (4º piso).
- Otras salas: *Mausoleo A*, *Mausoleo B*, *Esperanza* y *Piedad* (pendiente confirmar cuáles son Universal, 40 personas, y cuáles Esencial, 20 personas).
- Uso: en citas presenciales y recorridos de cierre nombrar la sala ("le muestro la sala Magna, en el 5º piso, donde estaría su familia"). Para clientes Premier, recorrer 5º/4º piso; no prometer salas Premier a clientes Universal/Esencial.

## Contrato Gayosso (Contrato de prestación de servicios funerarios a futuro, PROFECO 3692-2022) — argumentos verificados

Usar en presentaciones solo lo que está aquí (fuente: contrato de adhesión, págs. 3–8):
- *Sin intereses*: el monto total ya contempla todo; no hay gasto, interés ni cargo adicional si paga a tiempo. (Atraso: interés moratorio 3% mensual; >90 días puede rescindirse.)
- *Precio congelado*: los montos no pueden modificarse sin consentimiento escrito del cliente.
- *Garantía de cancelación*: 5 días hábiles tras la firma para cancelar con devolución íntegra. Después aplica pena convencional de 48% de lo pagado.
- *Beneficio por fallecimiento del titular (quita)*: si el titular fallece antes de terminar de pagar, Gayosso condona el saldo de UN servicio para el propio titular, si: va al corriente, pagó ≥25% del contrato, pasaron ≥90 días desde la firma y tenía 18–60 años al firmar. Una sola vez, intransferible.
- *Titular sustituto*, beneficiarios y usuarios designables y modificables en cualquier momento.
- *Cesión*: puede ceder el contrato a otra persona pagando 10% del precio vigente.
- *Pagos anticipados* sin penalización.
- *Servicio 24/7, 365 días*, tel. 800-716-1616. Si la agencia no tiene disponibilidad, se presta en otra agencia de igual o superior categoría sin costo.
- *% mínimo pagado para usar un servicio antes de liquidar*: servicio individual 100%; dúplex 50% / 100%; triplex/cuádruplex/paquetes integrales 50% / 75% / 100% (1er/2do/3er uso); capillas y jardines privados 100%. El saldo restante se liquida al usarlo. Mencionarlo con honestidad si preguntan.
- *NO incluido* (cláusula Quinta): derechos de inhumación ante autoridad, apertura/cierre de fosas y nichos, grabado de lápida, cuota de mantenimiento anual (fosas/nichos), gestión de actas de defunción y derechos gubernamentales.
- Cremación: si se elige cremar, Gayosso informa si el ataúd sirve para cremación o si hay ataúdes especiales; puede haber diferencia de precio.
- Pago domiciliado a tarjeta de crédito o pagaré como garantía de mensualidades.
- No guardar en este repo (es público) nombres, firmas ni datos de clientes que aparezcan en contratos.

## Contrato Gayosso COMPLETO (PROFECO 3692-2022, leído entero el 2026-12-16)

Mismo contrato de adhesión para servicios, nichos y propiedad; cambian carátula y Anexo Descriptivo. Versión electrónica de ~16–17 páginas: carátula A–E, términos F (cláusulas Primera a Décima Primera), G publicidad, H control interno, Anexo Descriptivo, INE, Anexo de Instrumentos de Primer Pago, solicitud de factura, Anexo de Cargo Recurrente a TDC, constancia de firma electrónica (Legalario). La copia leída era de un cliente real: NO se guardó (nombre, domicilio, tarjeta). Lo nuevo respecto a lo ya registrado arriba:
- USO ANTES DEL % (RESUELTO): se cubre solo lo que falte para el porcentaje; ese abono se aplica a las ÚLTIMAS mensualidades y se siguen pagando las mensualidades normales (no se liquida el saldo). Nicho + servicio en el mismo evento: porcentaje de la segunda posición. % sobre el valor total del contrato.
- QUITA: una sola vez POR TITULAR, sin importar cuántos contratos o paquetes tenga; no pasa al nuevo titular por cesión; lo pagado arriba del 25% no se devuelve.
- ANEXO: nombre oficial "Anexo para designación o cambio de: beneficiarios y/o titular sustituto y/o usuarios" (lo da la empresa o en gayosso.com). Beneficiarios: hasta 2, en orden, responsables solidarios, firman aceptación (menores: padre/madre/tutor judicial). Titular sustituto ("Autorizado"): mayor de edad, decide el uso y nombra usuarios, no puede asumir titularidad (salvo juez), ceder ni vender, acepta por escrito, removible. Usuarios: cambio sin costo por escrito, no firman. Carátula pide "Datos de contacto" distintos a usuarios y sustituto.
- NOGALAR ANTES DE ABRIR (Anexo Descriptivo de contratos FCN1/MIN1): servicio en Capillas Marianas con las mismas condiciones; nicho provisional o definitivo equivalente en Marianas, y Gayosso reubica las urnas a Nogalar a su costo. Argumento fuerte de preventa.
- Ataúd/urna "en custodia": se entrega misma especie, modelo y calidad o igual/mejor. Ambivalencia limitada al valor del paquete; productos fuera del paquete a precio de contado vigente. Cambio de agencia sin Multiplaza: 20% del contado vigente del paquete en la nueva agencia; Multiplaza con restricción escrita para Félix Cuevas y Lomas Memorial (pagan diferencia).
- Sin sala disponible: agencia más cercana de igual o superior categoría; caso fortuito: domicilio particular en la misma ciudad sin cargo, o reembolso total sin pena.
- Perfeccionamiento: a los 5 días hábiles; Gayosso valida en 20 días hábiles y asigna número de contrato definitivo (puede terminarlo devolviendo todo si hay error o falsedad). Cancelación en 5 días: aviso fehaciente por escrito, devolución en 5 días hábiles, no aplica si ya se usó. Después: terminación por acuerdo con pena 48%; contratos usados en parte no se cancelan; con > 1/3 pagado y mora, el cliente elige pena o pagar saldo + intereses.
- Pagos: dentro de los 5 días naturales siguientes al vencimiento; efectivo limitado por ley antilavado; garantía con domiciliación TDC y/o pagaré causal. Mora 3% mensual; > 90 días la empresa elige exigir todo o rescindir. Primer pago puede repartirse en varias tarjetas; cargo recurrente se revoca con 30 días de aviso a Cobranza.
- Solicitud del servicio: 800 716 1616 (o *247) con número de contrato, titular, sustituto/beneficiarios/usuarios y nombre del finado + certificado de defunción; en agencia: solicitud, acta de nacimiento, certificado e ID del finado. Se presta a titular, sustituto, beneficiarios con aceptación o usuario designado. Copia de contrato/título: costo administrativo.
- Propiedad sin ubicación: se asigna al solicitar el servicio; construido o en 180 días. Si nadie reclama el contrato al morir el titular: no se cancela, genera mora y a 10 años se trata como abandonado.
- Factura solo al titular (RFC genérico si no hay); 30 días para corregir (diciembre hasta el 31). Atención a clientes 10 días hábiles, L–V 9–17; aclaración de estados de cuenta 10 días hábiles. Controversias: PROFECO; tribunales CDMX. Sin cargos ni servicios no autorizados; publicidad a terceros opt-in.
- Material para el cliente: propuesta/contrato_lo_que_debe_saber_cliente.md (4A–4D, post-venta 6, respuestas cortas); guía del asesor: propuesta/guia_ceo_3categorias_asesor.md sección 2b.

## Anexo de Beneficiarios (formato oficial en blanco, compartido 2026-12-16)

Archivo: propuesta/kit_cliente/anexo_beneficiarios_gayosso.pdf (2 páginas, se imprime por ambos lados; ORIGINAL empresa / COPIA cliente). Respuestas listas por pregunta: propuesta/anexo_beneficiarios_respuestas.md (usarlas SIEMPRE que el cliente pregunte por beneficiarios, titular sustituto, usuarios, quién decide, si el beneficiario paga, menores, firmas, cambios o dónde se entrega).
- Fundamento: LFPC y NOM-036-SCFI-2016. Encabezado: fecha, plaza, sucursal, número de contrato, sociedad, nombre del titular. Se marca Designación o Cambio y la figura (titular sustituto / beneficiarios / usuarios).
- Si el titular no nombra a nadie, SOLO él puede instruir uso y destino del contrato.
- BENEFICIARIOS: hasta 2, en orden; firma de aceptación OBLIGATORIA + copia de identificación; son RESPONSABLES SOLIDARIOS de todas las obligaciones; al fallecer el titular adquieren derechos y obligaciones en el orden señalado. Menores: acreditar patria potestad o tutor nombrado por juez. Datos: nombre, tipo de ID, domicilio completo, tel. fijo, celular, correo.
- TITULAR SUSTITUTO ("Autorizado"): 1, mayor de edad, firma de aceptación + copia de ID, mismos datos; decide el uso y señala usuarios en ausencia del titular; NO puede ceder, traspasar, enajenar ni adjudicarse la titularidad.
- USUARIOS: según servicios contratados (3 renglones); solo nombre y parentesco, NO firman; cambio SIN COSTO en cualquier momento; nombrados de antemano, no se requiere presencia del titular para usar el servicio.
- Firmas finales: titular (conformidad) y Atención a Clientes. Aviso de privacidad de Gayosso Servicios Corporativos. Un anexo por contrato. Se entrega en Aramberri 1115 Ote. con copia de INE de beneficiarios y sustituto.
- Sin confirmar: entrega escaneada o por Soy Cliente; costo de cambiar beneficiarios/sustituto (el formato solo dice "sin costo" para usuarios). Honestidad: decir que el beneficiario es responsable solidario; nunca presentarlo como "seguro" ni testamento.

## Argumentos oficiales de gayosso.com (extraídos 2026-11-10; usar en textos e imágenes de confianza)

- *Contigo desde 1875*: 150 años; fundada por Eusebio Gayosso tras perder a su madre, para simplificar trámites y acompañar a las familias. Primera agencia en el Hotel Gillow (CDMX).
- *Más de 2 millones de mexicanos confían en Gayosso*; más de 830 mil familias acompañadas.
- *La única funeraria con servicio integral*: previsión, capillas, mausoleos y cementerios propios.
- Presencia nacional (sitio web): 24 agencias, 23 cementerios y 21 mausoleos (la presentación local decía 17 mausoleos: usar 21).
- Calidad: ISO 9001 y norma UNE de servicios funerarios; NPS certificado por tercero.
- Planes funerarios: "Planifica y ahorra · 100% transferible · Inhumación o cremación · Plan personalizado". Atención inmediata 24/7.
- Agencias: cafetería, florería, capilla ecuménica, crematorio, nichos, estacionamiento, wifi, valet parking, accesibilidad, elevador.
- *Gayosso MED*: telemedicina y segunda opinión médica; descuentos de 5% a 25% en medicamentos y farmacias; 1 servicio de ambulancia al año; cuestionario de salud. (Se regala en la preventa Nogalar, "aplican restricciones".)
- *Gayosso Contigo*: plan de lealtad para clientes, descuentos con +1,500 aliados, app iOS/Android (gayossocontigo.com).
- Otros: servicio internacional (traslados, acta apostillada), Rest In Cloud (obituario digital, mural conmemorativo), Pet Love Story (mascotas), florería en línea, asistencia emocional (guías de duelo).
- Testimonios públicos: "Nunca me esperé el gran servicio que nos ofrecieron" (Familia Ávila); "Empresa muy atenta y con personal muy cálido y humano" (Familia Baltazar).
- Imagen de confianza: propuesta/por_que_gayosso.html (render nocturno de Nogalar).

## Catálogo de propiedades Gayosso 2025 (Drive: CATÁLOGO_PROPIEDADES_25.pdf, leído 2026-11-10)

Todas: uso perpetuo, cuota anual de mantenimiento y/o conservación, inventario varía por plaza, imágenes ilustrativas. Medidas interiores aproximadas:
- Cementerio: *Nicho exterior* 30×60×30 cm, mármol (chico 2 urnas, grande 4, familiar 6). *Lote tipo americano* 0.93×2.30×0.76 m, lápida y florero, 2 o 4 gavetas. *Gaveta mural* 0.90×2.50×0.80 m, tapa de mármol, 1 gaveta (doble: 2, altura 1.60 m; triple: 3; *obispal*: 1, 2.50 m de frente). *Ciprés ecológico* 30×40×35 cm con árbol ciprés, 1 urna. *Sendero memorial* 67×30×30 cm forrado de mármol con jardinera, 4 urnas.
- Producto mayor: *Jardín privado* 7.99 m² (2.24 × 2.94 m), 4 gavetas / 4 osarios BAJO PISO, muros inferiores de block y superiores de tabique rojo, repisón y tapas de concreto. *Jardín familiar* 12.51 m² (3.30 × 3.10 m), 8 gavetas / 8 osarios bajo piso. *Capilla estándar* 11.42 m² (3.34 × 3.42 m), 6 gavetas / 6 osarios sobre o bajo piso, loseta, cancel de aluminio y cristal. *Capilla clásica* 10.96 m² (3.20 × 3.42 m), 6/6, puerta en arco y cúpula. *Capilla premier* igual a clásica + detalles de cantera. *Capilla doble romana* 7.34 m² (2.71 × 2.71 m), 5 gavetas / 4 osarios sobre piso.
- Mausoleo: *Nicho interior* mueble MDF con melamina, cristal claro; individual 1 urna, chico 2, grande 4, familiar 6.
- Escalera de venta del jardín privado: si la familia es de más de 4 → jardín familiar (8); si busca construcción cerrada → capillas (6).

## Contrato Gayosso aplicado a PROPIEDAD (jardín privado, nichos, gavetas, capillas) — leído del contrato PROFECO 3692-2022 el 2026-11-09

Mismo contrato de adhesión que los servicios funerarios. Puntos clave para explicar al cliente de propiedad (sin datos del cliente de la copia revisada):
- *Perpetuidad* (cláusula Tercera): el derecho de uso de fosas, nichos, gavetas y jardines es a perpetuidad conforme a la legislación aplicable. Al liquidar, Gayosso emite *Constancia de Pago Total* y el *Título de Derecho de Uso a Perpetuidad* (cláusula Sexta), con plano de ubicación.
- *Uso*: capillas y jardines privados requieren *100% pagado* para usarse (tabla de la cláusula Octava). El contrato puede usarse a partir de *15 días de la firma*; antes se trata como necesidad inmediata (precios de lista de uso inmediato, abonando lo pagado).
- *Lugar en construcción*: si el lugar aún no está construido, Gayosso debe tenerlo disponible en máximo 180 días naturales; si no, paga pena convencional al cliente.
- *Mantenimiento anual* (Quinta): obligatorio; se cobra a partir de los 6 meses de la adquisición o al primer uso, lo que ocurra primero. Para usar el lugar hay que estar al corriente. Montos en gayosso.com (tabla interna: jardines $2,800 + conservación $1,050, confirmar).
- *Abandono*: lugares sin inhumación, depósito de cenizas ni pago de mantenimiento por 10 años se consideran abandonados y Gayosso puede recuperarlos (con notificación previa y exhumación). Decirlo con honestidad: el mantenimiento al corriente protege la perpetuidad.
- *No incluido / a cargo del cliente*: derechos de inhumación ante autoridad, apertura y cierre (maniobras), grabado de lápida, mantenimiento anual, gestión de actas, derechos de traslado y permisos de inhumación, exhumación, reinhumación o cremación.
- *Beneficiarios*: hasta 2; titular sustituto designable y removible; usuarios designables y modificables por escrito.
- *Cesión*: al corriente, pagando 10% del precio vigente; Gayosso responde en 30 días naturales.
- *Pagos*: anticipados sin penalización; sin intereses pagando a tiempo; mora 3% mensual; >90 días puede rescindirse. Domiciliación a tarjeta de crédito o pagaré como garantía.
- *Cancelación*: 5 días hábiles tras la firma con devolución íntegra (aviso fehaciente por escrito). Después, pena convencional de 48% de lo pagado. Contratos ya usados (incluye Jardines Privados) NO pueden cancelarse: se mantienen hasta su liquidación.
- *Quita por fallecimiento del titular*: aplica solo a UN servicio funerario del titular; NO condona lotes, gavetas, criptas o nichos restantes: no prometerla en propiedad.
- Incumplimiento de Gayosso: devuelve lo pagado + 48%. Controversias: PROFECO. Atención a clientes L–V 9:00–17:00.

## Asesoría nivel CEO (regla del usuario 2026-12-16, aplica a TODA propuesta desde hoy)

- Cada propuesta y cada primera respuesta a leads lleva, además de cifras, una capa de pensamiento.
- El mensaje al cliente abre con UNA pregunta abierta de reflexión (escenario, no precio).
- Al usuario se le entrega aparte una "Lectura CEO" de 2–3 líneas: qué decisión real toma ese cliente, qué riesgo hay de perderlo y qué pregunta abierta usar en la llamada o cita.
- Tres marcos:
  - *Arquitecto del Día D* (operativo): quién recibe la llamada, quién paga ese día, quién decide entre cremación e inhumación.
  - *Estratega patrimonial*: precio congelado, sin intereses, nicho a perpetuidad, quita del titular, comparado contra el costo de no decidir.
  - *Guardián del legado*: conflicto familiar, conversación pendiente con los hijos, lugar de reunión.
- Orden por defecto: Día D para abrir, Legado para profundizar, Patrimonio para cerrar.
- Una pregunta abierta por mensaje.
- Nunca culpa, miedo ni urgencia médica: la urgencia es solo de calendario.
- Nunca "seguro".
- Indicador clave: costo por CONTRATO (noviembre ≈ $1,131 de pauta por contrato) y el % de conversaciones que contestan la primera pregunta abierta.
- Banco de preguntas y guía: propuesta/asesoria_ceo.md.

## Operación

- Editar un conjunto o campaña activa por MCP lo pausa automáticamente: reactivar campaña y conjunto después de cada edición.
- Tras cambiar segmentación, no volver a tocar el conjunto en 5–7 días (fase de aprendizaje).
- Números extranjeros de spam (+234, +92, +91, +62, etc.): no responder, bloquear y reportar en WhatsApp.

## Información operativa Gayosso (compartida 2026-11-06, consultar cuando se requiera)

Medios de pago de mensualidades (para clientes ya contratados, post-venta):
- *Oxxo*: pedir "pago de servicios Gayosso" con el número de referencia del contrato (uno por contrato; si no lo tiene, pedirlo en módulos o al 800 701 7830). Solo efectivo, con costo por servicio; conservar comprobante.
- *Liga de pago al celular*: llamar al 800 701 7830, pedir liga de pago, dar número de contrato o nombre del titular y celular; llega un mensaje con liga al banco para pagar con tarjeta de crédito o débito.
- *Caja en agencias Gayosso*: con número de contrato y de cliente (o nombre del titular) y monto; efectivo, crédito o débito.
- *Transferencia*: llamar al 800 701 7830, pedir pago por transferencia; llega una CLABE SPEI de un solo uso con vigencia de 24 h; transferir el monto EXACTO indicado.
- *Portal "Soy Cliente Gayosso"* (gayosso.com > Soy cliente): consultar servicios del contrato, descargar contratos digitales, estado de cuenta, pagar en línea con tarjeta, descargar facturas y actualizar beneficiarios y titular sustituto. Registro con QR del folleto oficial.
- Emergencia funeraria *247; 800 GAYOSSO (800 429 6776); redes @GayossoOnline. (No poner los 800 en imágenes de propuesta; sí en mensajes post-venta/bienvenida.)

Cuotas anuales de mantenimiento (tabla interna; usar para responder "¿cuánto es el mantenimiento?"):
- TABLA "CLUSTER 1" (compartida 2026-11-10, más reciente; confirmar si Monterrey es Cluster 1): gaveta mural / 4 gavetas / Ciprés $1,520; sendero memorial $1,520; jardines $2,530; capillas $3,165. Si se confirma, usar estas cifras en lugar de las de abajo.
- Nicho chico/individual $1,150; nicho grande/familiar $1,700; gaveta mural/4 gavetas/Ciprés $1,700; jardines $2,800; capillas $3,500; sendero memorial $1,700 (aplica en cementerios y mausoleos Gayosso, incl. Monterrey).
- Cuota de conservación: lote gaveta 2G/3G/4G, lote preferencial y gaveta mural $750; capilla, jardín familiar y jardín privado $1,050; nichos $900. (Confirmar con oficina si el nicho paga mantenimiento + conservación o solo una.)

Claves de producto por oficina de ventas:
- Oficinas: [CJ04] Cementerio Jardines del Descanso, [FCN1] Fun. Cap. Nogalar, [GCM8] Funeraria Capillas Marianas, [MC26] Mausoleo Capilla Marianas, [MIN1] Maus. Nogalar.
- Nogalar: Esencial 827291, Universal 827292, Premier 827294. Marianas: Esencial 826882, Universal 826885, Premier 826890.
- Condiciones de pago y descuento base (sin promoción): M036 efectivo 0%; DD36 débito 3%; D036 crédito 8%; D035, D020, D048 crédito 12%; P001 contado 12%. OJO: la tabla marca D035 como T. CRÉDITO; el 2026-11-06 el usuario dijo que la oferta D035 de nicho aplica crédito o débito: confirmar antes de prometer débito en D035.

Listas de precios de NICHOS y paquetes (precio de lista, rebaja comercial vigente noviembre 2026, sin promoción de servicios):
- Maus. Nogalar (MNM1): nicho chico zona maus piso 5 sup 827302 $32,000 (30%); med 827303 $43,205 (30%); inf 827304 $37,600 (30%); nicho grande zona maus piso 5 sup 827305 $64,000, med 827306 $86,405, inf 827307 $75,205 (30%); nicho fam cab zona maus piso 5 sup 827308 $166,395 (40%), med 827309 $224,650 (30%), inf 827310 $195,520 (40%); nicho grande cab z maus piso 5 sup 827311 $83,200, med 827312 $112,320, inf 827313 $97,760 (40%); nicho chico z Premier piso 5 sup 827314 $44,800 (40%), med 827315 $60,485 (30%), inf 827316 $52,640 (40%); nicho grande z Premier piso 5 sup 827317 $89,600, med 827318 $120,970, inf 827319 $105,285 (40%); nicho fam cab z Premier piso 5 sup 827320 $232,955, med 827321 $314,510, inf 827322 $273,730 (40%); nicho grande cab z Prem piso 5 sup 827323 $116,480, med 827324 $157,250, inf 827325 $136,865 (40%).
- Maus. Cap. Marianas (GG34): nicho familiar cabecera mausoleo med 823571 $193,935 (25%); nicho grande cabecera capilla s/i 823884 $143,655 (25%); nicho grande zona capilla niv. medio 823359 $149,180 (30%); nicho grande cabecera Premier med 824277 $135,755 (25%); nicho grande zona capilla sup/inf 823358 $110,505 (30%); nicho grande zona Premier niv. medio 821962 $104,430 (30%); nicho grande cabecera mausoleo med 823550 $96,965 (25%); nicho grande cabecera Premier s/i 824278 $100,560 (30%); nicho chico zona capilla niv. medio 823356 $74,590 (25%); nicho grande zona mausoleo niv. medio 821967 $74,590 (15%); nicho grande zona Premier sup/inf 821964 $77,355 (25%); nicho grande cabecera mausoleo s/i 823562 $71,825 (25%); nicho chico zona capilla sup/inf 823357 $55,250 (25%); nicho chico zona Premier niv. medio 821960 $52,215 (25%); nicho grande zona mausoleo sup/inf 821968 $55,250 (15%); nicho chico zona mausoleo niv. medio 821965 $37,295 (5%); nicho chico zona Premier sup/inf 821961 $38,680 (20%); nicho chico zona mausoleo sup/inf 821966 $27,625 (15%).
- Cementerio Jardines del Descanso (GG12): capilla clásica SP 6G 6O 824991 $838,340 (0%); capilla Premier SP 6G 6O 825064 $898,220 (0%); capilla clásica BP 6G 6O 824992 $1,013,480 (0%); jardín privado 4G 4OS 824751 $350,300 (5%); sendero memorial Premier sup 826616 $130,820, medio 826617 $109,140, inf 826618 $87,460 (35% total: 30% + 5% "150 años"); gaveta mural preferencial med 826491 $109,780 (35%), inf 826492 $97,230 (40%), sup 826490 $84,685 (30%); nicho chico preferencial med 826494 $78,525, inf 826495 $66,125, sup 826493 $53,725 (25%); paq. ecológico Ciprés Italiano 824763 $47,385 (0%).
- Estas rebajas son las de la tabla; el precio final real se toma SIEMPRE del Cotizador (las promociones de paquete pueden sustituirlas).

Plantillas de imagen: guardadas en el repo en `propuesta/` (render.js + logo.jpg + HTML base) porque el scratchpad se borra al reiniciar el contenedor. Render: `node propuesta/render.js <html absoluto> <png>` (Chromium/playwright preinstalado). Desde 2026-11-11 render.js pone sola la fecha del día (hora de Monterrey) en el encabezado ".top .d": siempre volver a renderizar antes de reenviar una imagen.

## Manual del asesor Gayosso (páginas compartidas por el usuario 2026-11-13)

Glosario oficial (usar estas definiciones al explicar a clientes):
- Previsión: prepararse para el futuro, planificar un entorno de bienestar familiar ante situaciones que inevitablemente habrán de suceder.
- Funerario: servicio que inicia con el traslado de la persona fallecida a la capilla y termina con el traslado al cementerio, panteón o crematorio.
- Sepelio: evento de inhumación y exequias. Inhumación: dar sepultura. Exhumación: extraer restos de su sepultura. Cremación: reducir un cuerpo a cenizas. Embalsamado: preparación del cuerpo para conservarlo en estado natural.
- Perpetuidad: propiedad adquirida para siempre.
- Cortejo: personas que acompañan al fallecido a su destino final. Póstumo: honras de carácter genérico. Exequias: honras de carácter religioso. ECUMÉNICO: sin religión predeterminada (argumento de salas sin imágenes).
- Restos áridos: osamenta. Mausoleo: conjunto de criptas, osarios y nichos sobre tierra. Camposanto: sitio en sector religioso. Panteón: lugar para inhumar restos y cenizas "sin igualdad"; Cementerio: "con igualdad".
- Lápida: piedra con datos del fallecido. Lote: terreno donde se construyen las gavetas. Gaveta: espacio bajo tierra delimitado por construcción. Cripta: espacio en muro para restos humanos. Osario: espacio en muro para restos áridos. NICHO: espacio en muro donde se depositan CENIZAS. Urna: recipiente de cenizas. Ataúd: objeto donde se depositan restos humanos.
- Catafalco: base para el ataúd en exequias. Cirio: vela de exequias. Atril: mueble para libros. Esquela: aviso de fallecimiento en periódico o entregado personalmente.

Sistema de trabajo y "Mi Fórmula Personal de Éxito" (llenar el 1° de cada mes con el GDV):
- Embudo: Contactos → Prospectos (mostraron interés y dan seguimiento) → Citas (nuevas y reprogramadas) → Contratos. Registro diario en el Cuaderno de Trabajo.
- Cálculo (ejemplo del manual): objetivo de ventas ÷ precio promedio de contrato = contratos necesarios (140,000 ÷ 35,000 = 4); contratos × 100 ÷ % citas→ventas = citas (4 ÷ 15% = 27); citas × 100 ÷ % prospectos→citas = prospectos (27 ÷ 10% = 267); prospectos × 100 ÷ % contactos→prospectos = contactos (267 ÷ 25% = 1,067). Los % salen del mes anterior (tablero del GDV). Ventas netas sin renegociaciones ni cambios de paquete.
- Fuentes de prospección: referidos, guardias, módulos, bases de datos, cambaceo, otros (agregar Meta Ads/WhatsApp como fuente propia).
- Uso con la campaña: cada conversación de WhatsApp del anuncio = 1 CONTACTO; con el costo por conversación (~$15) se puede presupuestar los contactos que exige la fórmula. NO guardar aquí ventas, comisiones ni sueldo reales del usuario (repo público).

## VIGENTE AL 1-ENE-2027 (resumen del historial 2026)

El historial completo de oct–dic 2026 (ventas, métricas por día, cada imagen generada, cada captura) está en `propuesta/historial_2026.md`. Consultarlo con grep cuando haga falta un dato viejo; aquí queda solo lo vigente. Las entradas nuevas de 2027 se agregan al final de este archivo, en "Historial 2027".

### Reglas de trabajo vigentes
- NIVEL CEO en todo (propuestas, textos, anuncios, métricas), desde el contexto del giro funerario en México y de Grupo Gayosso. Cada mensaje al cliente lleva UNA pregunta abierta: Día D abre, Legado profundiza y Patrimonio cierra (aparte, "Lectura CEO" para el usuario). Correo, INE y la elección presencial o en línea se escriben como afirmación, nunca como la pregunta del mensaje.
- TODA propuesta parte del PRECIO DE LISTA (y la mensualidad de lista a 36 m). Después va cada opción con su ahorro contra la lista. Nunca solo el precio con promoción ni el tachado del Cotizador.
- Solo cifras CONFIRMADAS con captura del Cotizador; las derivadas se marcan "en folio" o se omiten. Las cifras de abajo son de diciembre 2026 (vigencia 31-dic): en 2027 reconfirmar con capturas nuevas, porque Gayosso anunció un incremento de precios desde el 1-ene-2027 (sin porcentaje: nunca dar cifra de aumento al cliente).
- Formato de imagen estándar: "150 años" (logo propuesta/logo_150_gayosso.jpg, listón, fotos reales, tabla desde lista, banda 150 años, folio en 3 pasos, pie con WhatsApp). Generadores `propuesta/gen_*.py`; render con `node propuesta/render.js`. Revisar que quepa en 1080×1350. Estados de WhatsApp 1080×1920 (zona segura: 270 px arriba y 340 px abajo).
- FOLIO: primero el correo (para separar la cita) y después la INE (valida el folio y da acceso a las instalaciones). Sin pago ni compromiso. Respeta propuesta y precio DENTRO DEL MES en que se genera (diciembre: hasta el 31). Si no llegan: "¿Me apoya con el pendiente de su INE y su correo electrónico?…" y explicar que son parte del protocolo de visitas.
- FIRMA: siempre mencionar JUNTAS las dos vías, presencial (Nogalar o Capillas Marianas, con folio y en el horario de la cita) y en línea (correo "Asegura hoy la paz del mañana", firma desde el celular). Al firmar solo se carga el primer pago; 5 días hábiles para cancelar.
- Visitas a Nogalar: solo con folio apartado y en el horario de la cita; "pregunte por Abraham" solo con esa condición. Horario de diciembre: L–V 9:00–16:00 y sáb 9:00–13:00 (confirmar el de 2027).
- Documentos para firmar: INE; comprobante de domicilio SOLO si el domicilio de la INE es distinto al actual; nombres de usuarios, beneficiarios y titular sustituto; si va a facturar, la constancia de situación fiscal AL INICIO.
- Cada contrato lleva su Anexo de Beneficiarios (mencionarlo en toda propuesta; uno por contrato).
- Certificado vacacional Royal Holiday: con TDC y con enganche D020 pagado con TDC; NO con débito (salvo excepción del asesor); con contado y P003 sin confirmar (no mencionarlo). Redacción general: SIEMPRE "Folios limitados · aplican restricciones" (regla 2027-01-02; antes "certificados limitados"), tarifa regular $24,995, cuota de reservación desde $3,999. Reservaciones hasta el 31-dic-2026: confirmar vigencia 2027 antes de ofrecerlo.
- Multiplaza (solo Premier): escribir "red de 24 agencias Gayosso en México". Solo si preguntan: se usa en 22 de 24 (no en Félix Cuevas ni Lomas Memorial, VIP en CDMX). Monterrey es Agencia A. Premier Pro = lujo completo; al usarlo no hay restricción de estatura ni peso (adulto o bebé).
- "Nicho de regalo" solo con 2 o más servicios y cuando el total sale por debajo de los servicios a lista. Con 1 servicio + nicho y en Premier + nicho: "precio de preventa / nicho incluido", nunca "regalo".
- Esencial: no tiene 2+1; 48 meses solo en contratos de más de $70,000 (1 Esencial: máximo 36 m).
- Uso del contrato: activo desde el día 15 de la firma. % mínimo: individual 100%; dúplex 50/100; triplex y paquetes integrales 50/75/100; capillas y jardines 100%. Antes del %, solo se cubre la diferencia (no se liquida todo). Quita del titular: 25% pagado, 90 días, 18–60 años al firmar, una vez por titular; cubre su servicio + un espacio.
- No incluido: capilla y oficio religioso se contratan al momento si la familia los desea (Marianas capilla $8,000 / sacerdote $5,000, solo EN PERSONA); oratorio + sacerdote + flores ≈ $13,500 y trámites ≈ $2,000 solo si preguntan; apertura de nicho $2,500 (cremación Gayosso) / $3,360 (externa), solo si preguntan; sala de extensión solo verbal en recorrido.
- Cuotas anuales (explicar SIEMPRE antes de firmar): nicho chico $1,150 + conservación $900; nicho grande/familiar $1,700 + $900; jardín privado $2,800 + $1,050. Desde los 6 meses o el primer uso; ajuste anual ≤ INPC.
- Salas de Esencial y Universal sin imágenes religiosas (ecuménico); en Premier se pueden retirar. Salas de Nogalar sin asignar por categoría: solo capacidades 20 / 40 / 60 personas.
- Nogalar antes de abrir: el servicio se presta en Capillas Marianas y el nicho se reubica a Nogalar a costo de Gayosso. Un contrato existente solo se usa en Nogalar si es Premier (o equivalente antiguo: Diamante, Total, Oro Multiplaza).
- Equivalencias antiguas: Memorial → Amplia → Oro → Esencial Pro; Plata/Plata Elite → Flexible → Platino → Universal Pro; Oro Multiplaza → Total → Diamante → Premier Pro. Mejorar de categoría pagando la diferencia existe (FAQ oficial): confirmar el procedimiento en oficina.
- Tarjetas de crédito autorizadas (solo memoria; usarla solo cuando el usuario la pida antes de la firma): HSBC, Santander, AmEx, Banamex, BBVA, Scotiabank, Inbursa, Afirme, BanBajío, Banjército, Banregio, Invex, Banorte, Falabella, Liverpool. No autorizadas: Nu, Plata Card, Stori, Nova Card, Mercado Pago, Vexi, DiDi, Klar.
- Contado diferido: se firma con la 1ª mensualidad y hay 55 días para liquidar al precio de contado. Talonario ya no existe en NL.
- Cifras del sector que se pueden citar con fuente: solo 4% de los mexicanos tiene plan de previsión (Expansión, abr-2026); los servicios funerarios subieron ~7% por insumos (El Financiero, 1-nov-2026; dato del sector, nunca "Gayosso sube 7%"); ~70% cremación en Monterrey (El Financiero, 2018). Gayosso: 150 años, 68 instalaciones, 13 estados, más de 3 mil trabajadores, firma electrónica.
- Prospección: hoy SOLO con Meta Ads (WhatsApp/Messenger). Las mujeres de 45 a 55 años son el 60% de quienes contratan: medir costo por CONTRATO, no solo por conversación.
- Privacidad (repo público): nunca guardar datos de clientes, montos de venta, comisiones ni credenciales. Nombres en capturas del Cotizador no se guardan. Lo privado va a Drive.

### WhatsApp, Meta y campañas
- WhatsApp principal 81 1627 6206 (restablecido 30-dic; el historial viejo está en el iPhone 11: intentar "Transferir chats" la 1ª semana de enero). Número temporal 81 8113 0365 (anuncios A2/B2 de diciembre). Bienvenida automática con menú 1 pareja / 2 papás / 3 tres o más / 4 nicho; los pies de imagen no lo repiten.
- Embudo con 5 etiquetas acumulativas (Contestó, Calificado, Folio, Cita, Firmó): propuesta/embudo_whatsapp_etiquetas.md. Tablero: propuesta/tablero/.
- Lo que rinde en Meta: oferta concreta + "desde $X" + regalo tangible (nicho) + foto real de Nogalar ($9–14 por conversación). Los anuncios "2+1" costaron $33–90. El público frío rinde ~2.5× más barato que el caliente; el caliente se desgasta en ~4 días. Máximo 2 anuncios por conjunto. Instagram casi no convierte.
- Subir presupuesto: solo +20% por cambio y cada 48 h o más; únicamente si hay 2 días completos con costo < $12, CTR ≥ 7%, frecuencia ≤ 1.6, gasto ≥ 95% del presupuesto y faltan 4 días o más para el fin. Pausar y reactivar seguido perjudica la entrega.
- Meta reporta en hora del Pacífico (2 h detrás de Monterrey). Tomar siempre la fecha que diga el usuario.
- Cierre 2026 (previsión): nov $10,202 / 453 conversaciones / 9 contratos (≈ $1,134 por contrato); dic $7,942 / 540 / 10 contratos (≈ $794). FRÍA `120257101274550768` terminó el 31-dic; conjunto `120257101281740768`.
- 2027: publicidad desde el sábado 2-ene, SOLO con capturas del Cotizador de enero (si hay ajuste de precio o extensión de preventa). Estructura: FRÍA de servicios con 2 conjuntos por zona (ABO): Nogalar ~65% (norte, "Gayosso ahora cerca de usted") y Capillas Marianas ~35% (poniente y sur, prestigio); campaña aparte de jardín privado publicada por el usuario desde SaleADSia, con revisión de Claude (checklist en el historial del 31-dic). Plan: propuesta/plan_2027/plan_enero_2027.md. Reporte semanal `trig_01KEQBXn1Lepcc3y4gVFKCn4` (lunes 8:47): falta agregarle el conector de Meta Ads.
- Pendientes 2027: meta de 1 millón ¿mensual o anual?; guion de transmisión en vivo por Nogalar; versículos de Génesis a Apocalipsis (canal y hora por confirmar; Reina-Valera 1909, nunca como argumento de venta); en febrero, página web del asesor y prueba de Google Ads (confirmar uso de marca con gerencia).
- Archivos clave: SISTEMA_MAESTRO.md (venta consultiva en 6 fases), propuesta/guion_venta_prevision.md, propuesta/guion_ceo_whatsapp_recorrido.md, propuesta/practica_diaria_ceo.md, propuesta/contrato_lo_que_debe_saber_cliente.md, propuesta/anexo_beneficiarios_respuestas.md, propuesta/libros/brian_tracy_aplicado.md, propuesta/kit_cliente/.

### Fotos
- propuesta/fotos_nogalar/: mejores, letrero_capillas_marianas_sn, fachada_letras_vertical_dia, fachada_noche_sin_texto, fachada_dia_letras, sala_catafalco_plantas, capilla_bancas_cruz_panel, nichos_madera_cristal, sala_estar_salones, logo_g_madera_iluminado, asesor_abraham_capilla (autorizada). No usar las que muestran obra, trabajadores o autos con placas (fachada_plaza_rampa*, fachada_autos_vertical*). Salas sin rotular categoría; capilla como "Capilla ecuménica".
- propuesta/fotos_marianas/ y propuesta/fotos_jardines_descanso/ (mejor: jardin_privado_pasillo_montana; nunca placas con nombres).
- Videos verticales: propuesta/videos_nogalar/.

### Precios confirmados diciembre 2026 (vigencia 31-dic; reconfirmar en 2027)
Formato: lista (mensualidad de lista 36 m) → opciones. TDC = tarjeta de crédito; DD = débito; P003 = 3 exhibiciones al precio de contado. (*) = captura de Capillas Marianas GCM8 usada en Nogalar: reconfirmar con clave Nogalar.

Servicios Nogalar (Esencial 827291, Universal 827292, Premier 827294):
- 1 Esencial: $48,300 (36 × $1,342.74) → TDC 36 × $1,111.79* · DD36 × $1,172.21 · 12 m $5,234.51 + 11 × $2,697.52 · contado $32,844.
- 1 Universal: $62,300.01 (36 × $1,731.94) → TDC 36 × $1,434.05* · 12 m $6,354.60 + 11 × $3,274.74 · P003 3 × $13,289.34 · contado $39,872.01.
- 1 Premier: $82,300.01 (36 × $2,287.94) → TDC 48 × $1,494.44* · TDC 36 × $1,894.41* · DD36 × $1,997.37 · 12 m $8,394.60 + 11 × $4,326.02 · contado $52,672.
- 2 Esencial: $96,600 (36 × $2,685.48) → 48 × $1,559.20 · 36 × $1,976.51* · DD35 $9,853.20 + 35 × $1,596.22 · D020 $13,137.60 + 35 × $1,497.69 · D024 $9,853.20 + 23 × $2,423.89 · D012 $9,853.20 + 11 × $5,077.68 · P003 3 × $20,605.94 · contado $61,824.
- 3 Esencial: $144,900 (36 × $4,028.22) → 48 × $2,338.80 · 36 × $2,964.77 · D020 $19,706.40 + 35 × $2,246.53 · D012 $14,779.80 + 11 × $7,616.52 · P003 3 × $30,908.91 · contado $92,736.
- Universal 2+1: $186,900.03 (36 × $5,195.82) → 48 × $2,514.06 · 36 × $3,186.93 · D035 $15,887.30 + 35 × $2,573.74 · D020 $21,183.06 + 35 × $2,414.87 · P003 3 × $33,225.01 · contado $99,685 · DD36 × $3,360.13*.
- Premier 2+1: $246,900.03 (36 × $6,863.82) → 48 × $3,321.14* · 36 × $4,210.02* · D035 $20,987.55 + 35 × $3,399.98 · D020 $27,983.40 + 35 × $3,190.11 · P003 3 × $43,891.14 · contado $131,686.58.

Paquetes integrales Nogalar (servicios + nicho, 30%):
- 2 Esencial + nicho chico sup 827302: $128,600 (36 × $3,575.08) → 48 × $1,816.24 · 36 × $2,302.35 · DD36 × $2,427.48 · D035 $11,477.55 + 35 × $1,859.36 · D020 $15,303.40 + 35 × $1,744.59 · D012 $11,477.55 + 11 × $5,914.76 · P003 3 × $24,002.93 · contado $72,016.
- 2 Esencial + chico medio 827303: $139,805 (36 × $3,886.58) → 48 × $1,974.49 · 36 × $2,502.96 · contado $78,290.80.
- 2 Esencial + chico zona Premier sup 827314: $141,400 → 48 × $1,997.02 · 36 × $2,531.51 · DD35 $12,619.95 + 35 × $2,044.43 · P003 3 × $26,392.03 · contado $79,184.
- 2 Esencial + chico zona Premier medio 827315: $157,084.99 → 48 × $2,218.54 · 36 × $2,812.32 · D020 $18,693.11 + 35 × $2,131.02 · P003 3 × $29,319.60 · contado $87,967.59 (regalo solo contado/P003/D020).
- 2 Esencial + grande sup 827305: $160,600 → 48 × $2,268.19 · 36 × $2,875.25 · contado $89,935.99 (regalo solo de contado).
- 2 Esencial + grande medio 827306: $183,005 → 48 × $2,584.62 · 36 × $3,276.38 · contado $102,482.80 (sin regalo).
- 3 Esencial + grande sup 827305: $208,899.99 → 48 × $2,950.34 · 36 × $3,739.98 · D020 $24,859.10 + 35 × $2,833.94 · contado $116,983.99.
- 1 Esencial + chico sup (20%): $80,300 → 36 × $1,643.00 · D020 $10,920.80 + 35 × $1,244.97 · P003 3 × $17,128.95 · contado $51,392.
- 1 Universal + grande medio (20%): $148,705.01 → 48 × $2,400.22 · D035 $15,167.91 + 35 × $2,457.20 · P003 3 × $31,720.56 · contado $95,171.21.
- 2 Universal + chico sup: $156,600.02 → 48 × $2,211.69 · 36 × $2,803.64 · D020 $18,635.40 + 35 × $2,124.44 · contado $87,696.01.
- 2 Universal + chico inf 827304: $162,200.01 → 48 × $2,290.78 · 36 × $2,903.90 · D035 $14,476.35 + 35 × $2,345.17 · D020 $19,301.80 + 35 × $2,200.41 · D012 $14,476.35 + 11 × $7,460.15 · P003 3 × $30,274.31 · contado $90,832.01.
- 2 Universal + familiar 827309: $349,250.02 → 48 × $4,932.53 · 36 × $6,252.69 · D020 $41,560.75 + 35 × $4,737.93 · P003 3 × $65,186.82 · contado $195,580.01.
- 2 Premier + chico sup: $196,600.02 (36 × $5,465.48) → DD36 × $3,711.06 · DD35 $17,546.55 + 35 × $2,842.54 · DD24 $17,546.55 + 23 × $4,316.45 · DD12 $17,546.55 + 11 × $9,042.32 · P003 3 × $36,695 · contado $110,096.
- 2 Premier + chico medio 827303: $207,805.02 → 48 × $2,934.87 · 36 × $3,720.37 · D035 $18,546.60 + 35 × $3,004.55 · P003 3 × $38,786.39 · contado $116,370.80.
- 2 Premier + chico zona Premier medio 827315: $225,085.01 → 48 × $3,178.92 · 36 × $4,029.74 · D020 $26,785.12 + 35 × $3,053.50 · D012 $20,088.84 + 11 × $10,352.45 · P003 3 × $42,011.66 · contado $126,047.59.

Nichos solos Mausoleo Nogalar (piso 5; zona Mausoleo 827302–827313, zona Premier 827314–827325; chico 2 urnas, grande 4, familiar 8 con urna Gayosso / mínimo 6 externas):
- Chico sup 827302: $32,000 (36 × $889.60) → 36 × $818.43 · contado $25,600. Sin 48 m.
- Chico medio 827303: $43,205 (36 × $1,201.10) → 36 × $1,105.01 · contado $34,564.
- Chico inf 827304: $37,599.99 (36 × $1,045.28) → 36 m total $34,591.99 · contado $30,079.99.
- Chico Premier sup 827314: $44,800 (36 × $1,245.44) → 36 × $1,145.80 · D020 $7,616 + 35 × $868.22 · D012 $5,712 + 11 × $2,943.58 · contado $35,840.
- Chico Premier medio 827315: $60,485 → 36 m total $55,646.19 · contado $48,387.99.
- Grande sup 827305: $64,000 (36 × $1,779.20) → 48 × $1,291.26 · 36 × $1,636.86 · D035 $8,160 + 35 × $1,321.92 · D024 $8,160 + 23 × $2,007.36 · D020 $10,880 + 35 × $1,240.32 · DD12 $8,160 + 11 × $4,205.12 · P003 3 × $17,064.96 · contado $51,200.
- Grande medio 827306: $86,405 (36 × $2,402.06) → 48 × $1,743.31 · 36 × $2,209.89 · D035 $11,016.64 + 35 × $1,784.70 · D020 $14,688.85 + 35 × $1,674.53 · P003 3 × $23,039.03 · contado $69,124.
- Grande inf 827307: $75,205 (36 × $2,090.70) → 48 × $1,517.34 · 36 × $1,923.44 · D035 $9,588.64 + 35 × $1,553.36 · D020 $12,784.85 + 35 × $1,457.47 · P003 3 × $20,052.66 · contado $60,164.
- Familiar medio 827309: $224,650 (36 × $6,245.27) → 48 × $4,532.54 · 36 × $5,745.65 · D012 $28,642.88 + 11 × $14,760.63 · P003 3 × $59,900.68 · contado $179,720.

Capillas Marianas (GCM8/MC26; capturas de noviembre, reconfirmar):
- 2 Esencial 826882: mismas cifras que Nogalar (48 × $1,559.20 · 36 × $1,976.51 · contado $61,824).
- 2 Premier 826890: $164,600.02 (36 × $4,575.88) → 48 × $2,656.78 · 36 × $3,367.85 · contado $98,760.
- Universal 2+1 / Premier 2+1: mismas cifras de 48 m, contado y P003 que Nogalar; Universal DD36 × $3,360.13.
- 2 Esencial + chico Premier sup/inf 821961: $135,280 → 36 × $2,594.94 · D035 $12,936.15 + 35 × $2,095.66 · contado $81,168.
- 2 Esencial + chico Premier medio 821960: $148,814.99 → 48 × $2,251.87 · 36 × $2,854.57 · D035 $14,230.43 + 35 × $2,305.33 · P003 3 × $29,760.02 · contado $89,288.99.
- 2 Esencial + grande zona Capilla medio 823359 (4 urnas): $245,780 → 48 × $3,719.14 · 36 × $4,714.55 · P003 3 × $49,151.08 · contado $147,468.
- 2 Premier + grande zona Capilla medio 823359: $313,780.02 → 48 × $4,748.12 · 36 × $6,018.93 · contado $188,268.
- Agotados en Mausoleo Marianas: 821965, 821967, 821964, 821962.

Jardines del Descanso (CJ04; cifras del 8-nov, reconfirmar):
- Jardín privado 824751 (4 gavetas + 4 osarios, 4 servicios de inhumación): $350,300.01 (36 × $9,738.34) → contado $280,240.01 ($70,060 por lugar) · D020 $59,551 + 35 × $6,788.81 · D012 $44,663.25 + 11 × $23,016.46 · 48 × $7,067.65.
- Gaveta mural preferencial medio 826491 (1 lugar): $109,780 → 36 × $2,807.73 · 48 × $2,214.92 · contado $87,824.

Patrones confirmados: paquete integral servicios + nicho (30%) = lista × 0.70 × factor (contado 0.80; D036 0.92; D048 0.97; enganche 0.85), mensual D036 × 0.0278 y D048 × 0.0208. Nicho solo = lista × factor (mismos factores). 1 servicio + nicho (20%): contado × 0.64, D036 × 0.736, D048 × 0.776. Los derivados son referencia: siempre pedir captura antes del folio.

## Historial 2027
- 2027-01-01: MEMORIA SEPARADA (pedido del usuario). CLAUDE.md bajó de ~432 KB a ~68 KB: queda con reglas, referencias y la sección "VIGENTE AL 1-ENE-2027" (reglas de trabajo, WhatsApp/Meta, fotos y precios confirmados de diciembre). El historial completo de oct–dic 2026 (453 entradas), los formatos y cifras de octubre y el borrador de cierre 2026 se movieron sin cambios a propuesta/historial_2026.md (consultarlo con grep). Lo privado (clientes, ventas, contratos, tablero con nombres) va a Drive, no al repo. Recomendado hacer privado el repositorio.
- 2027-01-01: RECONOCIMIENTO (dato del usuario): en la 1ª semana de enero recibe reconocimiento de PRIMER LUGAR EN NUEVO LEÓN 2026 (nacional por confirmar). Uso como prueba social solo cuando lo reciba y gerencia autorice mencionarlo (bio de WhatsApp, estados, banda de confianza: "Asesor #1 de Previsión Gayosso en Nuevo León"); nunca inflarlo ni decir nacional sin confirmar. Pagos y comisiones: NO se registran aquí (repo público); van en su hoja de Drive.
- 2027-01-02: PRECIOS ENERO 2027 (dato del usuario): el Cotizador ya trae precios nuevos; se trabaja con ellos todo ENERO 2027. La PREVENTA NOGALAR CONTINÚA en 2027 con los nuevos precios. Febrero: sin información (no prometer vigencia más allá del 31-ene). Los precios de diciembre 2026 de la sección VIGENTE quedan SOLO como referencia histórica: no usarlos en propuestas ni anuncios; toda cifra de enero sale de capturas nuevas del Cotizador (lista + opción, por sede y clave). Folios de enero respetan precio hasta el 31-ene. Urgencia de calendario: "condiciones de enero"; nunca decir cuánto subió ni comparar con diciembre en cifras.
- 2027-01-02: PRECIOS ENERO SIMILARES a diciembre (dato del usuario). El usuario mandará capturas SEPARADAS por sede: Nogalar, Capillas Marianas y Jardines del Descanso (jardín privado). Aun siendo similares, las cifras de diciembre no se usan: cada propuesta y anuncio espera su captura de enero. CERTIFICADO VACACIONAL: escribir SIEMPRE "folios limitados" en textos e imágenes (sustituye "certificados limitados").

### Precios confirmados ENERO 2027 (vigencia 31-ene-2027; Fecha Precio 01/01/2027)
- 2 Esencial + nicho chico Mausoleo piso 5 sup 827302 (2 urnas), NOGALAR (oficinas MIN1/FCN1; claves 827291 + 827302), promoción 30%. Lista M036: $134,649.99 (Esencial $50,350 c/u + nicho $33,949.99), 36 × $3,743.27. Opciones (promo): contado P001 $75,403.99 (ahorro $59,246.00, 44.0%) · P003 3 × $25,132.15 · DD12/D012 $12,017.51 + 11 × $6,193.02 (total $80,116.74) · D024/DD24 $12,017.51 + 23 × $2,956.31 · D035/DD35 $12,017.51 + 35 × $1,946.84 · D020 $16,023.35 + 35 × $1,826.66 (total $80,116.74; ahorro $54,533.25, 40.5%) · D036 TDC 36 × $2,410.67 (total $86,714.59; ahorro $47,935.40, 35.6%; $1,332.60 menos al mes) · D048 TDC 48 × $1,901.69 (total $91,427.34; ahorro $43,222.65, 32.1%) · DD36 débito 36 × $2,541.68 (total $91,427.34). DD48 (débito 48 m) NO aplica. Nicho de regalo válido en TODAS las opciones (el máximo, $91,427.34, queda debajo de los 2 servicios a lista, $100,700).
- 2027-01-02: primera captura de enero registrada (2 Esencial + nicho chico sup Nogalar, arriba en "Precios confirmados ENERO 2027"). El usuario pedirá después el formato (imagen + texto).
- 2027-01-02: CERTIFICADO VACACIONAL, leyenda general en TODO texto e imagen: "Folios limitados · aplican restricciones" (junto a tarifa regular $24,995 y cuota de reservación desde $3,999).
- 2027-01-02: MEZCLA OBJETIVO 2027 (usuario): vender 60–70% Nogalar y 30–40% Capillas Marianas (ideal 50/50: las dos son Gayosso). Recomendación aceptada como punto de partida: presupuesto 60/40 (~$155 Nogalar / ~$105 Marianas por día, sobre ~$260): con $105 Marianas llega a ~50 conversaciones/semana y sale de aprendizaje. Medir por sede: costo por contrato y VENTA en pesos (Marianas lleva Universal/Premier, ticket mayor). Tras 7 días: si el costo por contrato de Marianas es igual o menor que el de Nogalar, pasar a 50/50 con la regla de +20% cada 48 h.
- 2027-01-02: INVERSIÓN META Q4 2026 (solo previsión): oct $5,509.56 / 174 conv · nov $10,202.15 / 453 · dic $7,941.61 / 540 = $23,653.32 / 1,167 conv ($20.27), promedio $7,884/mes (~$257/día). DECISIÓN DEL USUARIO: mantener la inversión de diciembre en Nogalar, NO bajarla a $155. Reparto 2027 recomendado: Nogalar $258/día (igual que dic, ~$7,900/mes) + Capillas Marianas $105/día aparte (~$3,200/mes) + jardín $100/día (~$3,100/mes) = ~$463/día (~$14,200/mes). Reemplaza el 60/40 sobre $260 de la entrada anterior.
- 2027-01-02: CAPILLAS MARIANAS, propuesta de arrancar en $126/día en lugar de $105 (pendiente que el usuario confirme): a $13–15 por conversación da 8–10/día; a $18–20, 6–7/día (~45–49/semana, sale de aprendizaje en 7–8 días). CALENDARIO DE LIQUIDEZ EN NL para planear el dinero: enero es cuesta de enero y se paga el predial con descuento (vender con mensualidad y enganche, no de contado); de abril a mayo llegan las devoluciones del SAT de la declaración anual de abril; mayo (personas morales hasta el 30-may) y junio traen el reparto de utilidades (PTU), que pesa mucho por la base industrial de NL; diciembre trae el aguinaldo (hasta el 20-dic) y los fondos de ahorro de las empresas. Los pensionados Ley 73 retiran de golpe sus saldos de AFORE (SAR 92 y Retiro 97) al pensionarse, un cruce natural con el jardín privado. JARDÍN PRIVADO: en enero, $100/día de prueba con enfoque en D020 y mensualidad; escalar de mediados de abril a junio y en noviembre–diciembre con el mensaje de contado.
- 2027-01-02: PRESUPUESTO DEFINIDO POR EL USUARIO (reemplaza las entradas anteriores de reparto): FRÍA de servicios en ABO, conjunto NOGALAR $260/día y conjunto CAPILLAS MARIANAS $140/día = $400/día (~$12,400/mes, ~1.6× el promedio del Q4 2026). Proyección: Nogalar ~18–20 conversaciones/día a $13–15; Marianas 7/día a $20 (~49/semana, sale de aprendizaje en ~7 días) o 9–10/día a $14–15. Ambos conjuntos se lanzan directo con ese monto (al ser nuevos no aplica el +20%). Jardín privado: fuera de los $400 (pendiente que el usuario confirme si va aparte desde SaleADSia o espera). Primer ajuste: al día 4, con la regla del +20% cada 48 h.
- 2027-01-02: JARDÍN PRIVADO EN ESPERA (decisión del usuario): no se lanza por ahora; el usuario lo revisa el lunes 4-ene. Arranque de 2027 solo con la FRÍA de servicios ($400/día: Nogalar $260 + Marianas $140).
- 2027-01-02: AUDIENCIAS DE REMARKETING (verificado en Meta): las tres audiencias de página, Retargeting Nogalar 120255465505980768, Público Unificado 120255894808770768 y AUD_NL_FanPageUnificada 120256036448630768, tienen la MISMA regla: page_engaged de la página 826648143857806 en 365 días, ~5,300–6,500 personas. Entra quien hizo algo con la página o con un anuncio: reaccionar, comentar, compartir, guardar, dar clic, tocar el botón de WhatsApp o Messenger, o visitar la página. NO entra quien solo vio el anuncio sin hacer nada, ni el seguidor que no ha interactuado en 365 días. Son duplicadas: excluir una equivale a excluir las tres. Recomendación: excluirla de la fría y trabajar a esas personas por WhatsApp (listas de difusión y estados), que no cuesta pauta; un conjunto de remarketing pagado solo a partir de la 2ª semana y con video del recorrido. COMPETENCIA (Biblioteca de anuncios, 2-ene-2027, anuncios activos con la palabra Gayosso en MX): en MTY anuncian páginas de asesores (Asesoría en Previsión MTY, Planes de Previsión Monterrey y otras), y Gayosso corporativo anuncia a nivel nacional Tu plan funerario desde $679 al mes, Aprovecha los precios 2026 y Conoce tu beneficio AIG. El cliente llega con esa referencia de precio: preguntar en oficina qué producto es el de $679 antes de que un cliente lo mencione. SUBASTA del 1er trimestre (patrón general, no medido en 2027): enero es la más barata del año, porque el comercio baja la pauta después de Navidad y Reyes; febrero sube un poco con San Valentín; marzo se mantiene estable; mayo se encarece con el Día de las Madres y el Hot Sale. Diciembre 2026 llegó a un CPM de $35–54. DIFERENCIADOR CEO frente a los compañeros: todos usan el mismo Cotizador, así que no se compite por precio. Se compite por velocidad de respuesta (menos de 5 minutos), abrir con una pregunta de Día D y no con una lista de precios, pasar a llamada en menos de 24 h, ofrecer las dos sedes con recorrido y folio, explicar antes de la firma lo que no se incluye y las cuotas, y pedir referidos en la firma y a los 30 días.
- 2027-01-02: GUION DEL CERRADOR creado en propuesta/guion_llamada_cerrador.md. Cubre la respuesta en menos de 5 minutos (una pregunta de Día D, versiones Nogalar y Capillas Marianas, con la liga de validación), el puente a la llamada con dos horarios y la llamada de 10 a 15 minutos: agenda, descubrimiento con las preguntas de Brian Tracy, resumen y confirmación, presentación desde precio de lista, cierres, y folio y firma presencial o en línea dentro de la llamada. Incluye también la honestidad antes de colgar (cuota del nicho y lo que no incluye), el mensaje resumen posterior, las objeciones por teléfono (entre ellas el anuncio corporativo de $679 y otro asesor que ofreció lo mismo) y la Lectura CEO. Métricas semanales: % con respuesta en menos de 5 minutos, % que pasa a llamada y % de llamadas que terminan en folio. Complementa a guion_ceo_whatsapp_recorrido.md.
- 2027-01-02: CAPILLAS MARIANAS DESDE SALEADSIA (decisión del usuario; sustituye al conjunto Marianas de la FRÍA): SaleADSia armó el plan Plan de Previsión Funeraria con 3 campañas, MX$3,297.50 por 30 días y ubicación Monterrey: Asesoría finan... (5 imágenes, $1,498.79/mes, Ventas), Créditos esp... (5 videos, $899.35/mes) y Asesoría inde... (5 imágenes, $899.35/mes). Correcciones: (1) presupuesto de Marianas a ~$4,340/mes ($140/día); $1,498.79 son ~$50/día y no sale de aprendizaje; (2) quitar del plan la campaña de créditos (fuera del alcance de este proyecto) y la tercera, porque las 3 se lanzan juntas y se llevarían $1,798 sin decisión; (3) ubicación: San Pedro Garza García, Santa Catarina y poniente y sur de Monterrey, sin la zona norte de Nogalar; (4) objetivo de mensajes por WhatsApp y no Ventas, porque la cuenta no tiene compras medidas con píxel; (5) aplicar el checklist de segmentación (home/frequently_in, placements manuales sin Audience Network, geo 0, excluir [DB][Lista de Clientes], WhatsApp 81 1627 6206). Después de publicar, revisar en Meta (solo lectura) la segmentación real. Fotos: el usuario busca en Drive; solo hay 5 fotos de Marianas en el repo (fachada_noche, sala_velacion_altar, sala_nichos_iluminados a 700 px, nichos_cristal_sala y nichos_mueble_ventanal).
- 2027-01-02: FOTO NUEVA propuesta/fotos_marianas/capilla_ecumenica_nichos_premier.jpg (2428x1619, foto profesional del Drive CAPILLAS_MARIANAS_36, sin personas ni placas; borde blanco recortado). Según el usuario: capilla u oratorio de Capillas Marianas con los nichos de zona Capilla (cristal iluminado, a la derecha) y, en la parte superior, los nichos zona Premier. Se ve la Sierra Madre por los ventanales. Rotular en anuncios "Capilla ecuménica y nichos · Capillas Marianas". Es la foto principal para el anuncio de nicho/Premier de Marianas en SaleADSia.
- 2027-01-02: FOTOS NUEVAS de recepción/lobby de Capillas Marianas (Drive CAPILLAS_MARIANAS_11 y _12, borde recortado): fotos_marianas/lobby_salas_estar_recepcion.jpg (salas de estar en piel, jardineras, muros verdes; una persona muy pequeña y no reconocible al fondo en recepción: USABLE) y fotos_marianas/lobby_jardin_interior_con_personas.jpg (ventanal al jardín interior, pero con dos personas caminando y una sentada: NO usar en anuncios sin recorte que las elimine). Rotular "Recepción y salas de estar · Capillas Marianas".
- 2027-01-02: ANUNCIOS CAPILLAS MARIANAS PARA SALEADSIA (5, 1080x1350, SIN precios): propuesta/gen_marianas_saleadsia_ene.py -> propuesta/marianas_ene/marianas_1_prestigio (fachada noche), 2_sala_premier (sala_premier_60_frontal), 3_con_ellos (lobby_jardin_interior_recorte), 4_nichos (capilla_ecumenica_nichos_premier), 5_recorrido (lobby_salas_estar_recepcion); .png y .jpg. Logo 150 años, etiqueta Condiciones de enero 2027, CTA WhatsApp 81 1627 6206, pie con dirección de Marianas. Sin certificado vacacional (vigencia 2027 sin confirmar) ni 2+1 (promo de enero sin captura). Fotos nuevas: sala_premier_60_frontal y sala_premier_60_jardin_diagonal (sala Premier 60 personas según el usuario; no se nombra cuál de las 4 es), lobby_jardin_interior (versión corregida por el usuario; queda una persona sentada al fondo) y lobby_jardin_interior_recorte (sin ella, la que se usa). Cuando lleguen capturas GCM8/MC26 de enero: versión con desde $X.
- 2027-01-02: CONFIRMADO POR EL USUARIO: en enero 2027 SIGUE aplicando el certificado vacacional Royal Holiday (mismas reglas: TDC y D020 con TDC, no débito; Folios limitados · aplican restricciones; tarifa regular $24,995; reservación desde $3,999) y el Anexo de Beneficiarios (uno por contrato). Ya se puede poner el certificado en anuncios y propuestas de enero. Pendiente: nueva fecha límite de reservación (la anterior era 31-dic-2026); no escribir fecha hasta confirmarla. El usuario enviará todas las cotizaciones de Capillas Marianas pedidas (1 Premier, Premier 2+1, Universal 2+1, 1 Universal, nicho chico zona Capilla 823357 y paquete).
- 2027-01-02: CERTIFICADO VACACIONAL 2027, VIGENCIA (dato del usuario; reemplaza la fecha del 31-dic-2026): ya no hay fecha fija de reservación. Una vez que es cliente con folio, tiene 3 meses para reservar y 6 meses para viajar. Esto se explica SOLO en la cita presencial. En anuncios, imágenes y textos se presenta como obsequio sujeto a requisitos: Certificado vacacional de obsequio · Folios limitados · aplican restricciones (con tarifa regular $24,995 y reservación desde $3,999), sin escribir fechas.
- 2027-01-02: PREMIER PRO 2+1 CAPILLAS MARIANAS, ENERO 2027 (oficina GCM8, clave 826890, 3 servicios, promoción "3 Previsión Gayosso Premier Pro + 33.33% de descuento"; Fecha Precio 02/01/2027, Fin Vigencia 31/01/2027). Lista M036: $257,250.00 ($85,750 c/u), 36 × $7,151.55. Opciones (ahorro contra lista): contado P001 $137,206.86 (tachado $205,800; ahorro $120,043.14, 46.66%) · P003 3 × $45,731.05 (total $137,206.86) · D012 TDC $21,867.34 + 11 × $11,268.97 · D024 TDC $21,867.34 + 23 × $5,379.37 · D035 TDC $21,867.34 + 35 × $3,542.51 · D020 TDC $29,156.46 + 35 × $3,323.84 (estas cuatro suman $145,782.29; ahorro $111,467.71, 43.33%) · D036 TDC 36 × $4,386.50 (total $157,787.89; ahorro $99,462.11, 38.66%; $2,765.05 menos al mes que la lista) · D048 TDC 48 × $3,460.36 (total $166,363.32; ahorro $90,886.68, 35.33%; $1,153.45 por servicio al mes) · DÉBITO: DD12 $21,867.34 + 11 × $11,268.97 · DD24 $21,867.34 + 23 × $5,379.37 · DD35 $21,867.34 + 35 × $3,542.51 (total $145,782.29) · DD36 36 × $4,624.90 (total $166,363.32). DD48 (débito 48 m) NO APLICA. 2+1 válido en TODAS las opciones: el total máximo ($166,363.32) queda debajo de 2 Premier a lista ($171,500), así que el 3º sale de obsequio. Certificado vacacional: solo con TDC (D0xx, incluido D020 con TDC), no con débito. Nombre del cliente de la captura NO se guarda.
- 2027-01-02: UNIVERSAL PRO 2+1 CAPILLAS MARIANAS, ENERO 2027 (oficina GCM8, clave 826885, 3 servicios, promoción "3 Previsión Gayosso Universal Pro + 33.33% de descuento"; Fecha Precio 02/01/2027, Fin Vigencia 31/01/2027; Multiplaza NO, Ambivalente SÍ, sala estándar). Lista M036: $194,700.03 ($64,900.01 c/u), 36 × $5,412.66. Opciones (ahorro contra lista): contado P001 $103,845.19 (tachado $155,760; ahorro $90,854.84, 46.66%) · P003 3 × $34,611.60 (total $103,845.19) · D012 TDC $16,550.33 + 11 × $8,528.94 · D024 TDC $16,550.33 + 23 × $4,071.38 · D035 TDC $16,550.33 + 35 × $2,681.15 · D020 TDC $22,067.11 + 35 × $2,515.65 (estas cuatro suman $110,335.54; ahorro $84,364.49, 43.33%) · D036 TDC 36 × $3,319.93 (total $119,421.99; ahorro $75,278.04, 38.66%; $2,092.73 menos al mes que la lista) · D048 TDC 48 × $2,618.98 (total $125,912.32; ahorro $68,787.71, 35.33%; $872.99 por servicio al mes) · DÉBITO: DD12 $16,550.33 + 11 × $8,528.94 · DD24 $16,550.33 + 23 × $4,071.38 · DD35 $16,550.33 + 35 × $2,681.15 (total $110,335.54) · DD36 36 × $3,500.36 (total $125,912.32). DD48 (débito 48 m) NO APLICA. 2+1 válido en TODAS las opciones: el máximo ($125,912.32) queda debajo de 2 Universal a lista ($129,800.02). Certificado vacacional solo con TDC (incluido D020 con TDC), no con débito. Nombre del cliente de la captura NO se guarda.
- 2027-01-02: CAPTURAS DE CAPILLAS MARIANAS DE ENERO COMPLETAS (el usuario): Premier 2+1 (826890) y Universal 2+1 (826885). ANUNCIOS CON PRECIO para SaleADSia: propuesta/gen_marianas_precios_ene.py -> marianas_ene/marianas_6_premier_precio (sala Premier; $1,153 por servicio = 48 x $3,460.36 TDC), 7_universal_precio (lobby jardín; $873 por servicio = 48 x $2,618.98 TDC, 3 servicios por menos de lo que cuestan 2) y 8_universal_o_premier (recepción; las dos tarjetas). Todos con certificado vacacional con TDC, Folios limitados · aplican restricciones, y pie con precio de lista, total y ahorro 35.33%.
- 2027-01-02: INSTAGRAM VERIFICADO EN META (solo lectura): @abrahamcutipaprevision (IG 17841479966901287) ya está disponible para anuncios en la cuenta 789501147519125, ligado a la página de previsión 826648143857806 (Abraham Cutipa | Planeación Patrimonial y Previsión Financiera). La cuenta también ve @abrahamcutipamx y @abrahamcutipaasesoria (otras páginas): en previsión usar SOLO @abrahamcutipaprevision. En SaleADSia falta tocar VINCULAR A ANUNCIOS (paso 4). Verificación en el portafolio: business.facebook.com/latest/settings/instagram_account.
- 2027-01-02: FRÍA NOGALAR ENERO PREPARADA EN META (BORRADOR, sin publicar; requiere OK del usuario). Se reusa la campaña ganadora 120257101274550768 (renombrada "Previsión Gayosso - FRÍA - WhatsApp - NL - NOGALAR ENE 2027", CBO $260/día, fin 31-ene-2027 23:59 Monterrey) y el conjunto 120257101281740768 (NL residentes 25–65, solo FB Feed/Historias/Marketplace, exclusiones de página y [DB], geo 0; fin 31-ene). Anuncios nuevos con WhatsApp 81 1627 6206: ENE A "Preventa Nogalar: el nicho va de regalo" 120258399646300768 (imagen propuesta/nogalar_ene/nogalar_ene_A_nicho_regalo, hash 3154e1e8639a8d6d2c321fd799368b04, letrero real) y ENE B "Empiece 2027 con su familia protegida" 120258399646310768 (nogalar_ene_B_empiece_2027, hash 24d36d3e6b7402353c02958ef52d9cff, fachada noche). Gancho: 2 Esencial + nicho chico sup de regalo desde $1,902 al mes (48 x $1,901.69 TDC), certificado con TDC, folios limitados · aplican restricciones. Advantage+ creative apagado. A2/B2 (81 8113 0365) pausados. Texto sin "abre" (apertura sin fecha confirmada). Generador propuesta/nogalar_ene/gen.py.
- 2027-01-02: PUBLICADA la FRÍA Nogalar enero (autorizó el usuario: "SÍ, PUBLICA LA CAMPAÑA DE NOGALAR"). Campaña 120257101274550768, conjunto 120257101281740768 y anuncios ENE A 120258399646300768 y ENE B 120258399646310768 quedaron ACTIVE / IN_PROCESS (en revisión de Meta); $260/día, fin 31-ene-2027 23:59 Monterrey. No tocar el conjunto 5–7 días. Primera lectura: 4-ene (día completo 3-ene). Regla para subir presupuesto: la de +20% cada 48 h.
- 2027-01-02: BIENVENIDA AUTOMÁTICA ENERO (WhatsApp 81 1627 6206) y respuesta rápida /pareja con cifras de enero: propuesta/bienvenida_enero_2027.md (reemplaza la de diciembre: sin "precio 2026" ni $1,816). Nombra las dos sedes porque el mismo número recibe los leads de Marianas (SaleADSia). Pendiente: capturas Nogalar de enero de 2+1 y de nichos solos para /papas, /familia y /nicho.
- 2027-01-02: BIENVENIDA FINAL (usuario): sin párrafo de oferta ni precio, porque el cliente nuevo no conoce la oferta anterior; el precio va en la respuesta por número. Saludo "¡Hola, gracias por escribir!" en vez de "buen día" (la bienvenida sale a cualquier hora). Texto en propuesta/bienvenida_enero_2027.md.
- 2027-01-02: FORMATO ENERO 2027 de respuesta 2 Esencial + nicho de regalo Nogalar (827291 x2 + 827302): imagen propuesta/esencial2_nicho_nogalar_ene2027 (.html/.png/.jpg; generador gen_esencial2_nicho_ene2027.py, toma el CSS de propuesta_cierre_dic). REGLA DEL USUARIO: encabezado SIN fecha del día, solo "Enero 2027" (render.js no lo cambia), para no rehacer la imagen cada día. 9 formas desde lista $134,649.99, certificado con TDC "Folios limitados · aplican restricciones", folio al 31-ene, visita con cita sin horario fijo (horario 2027 sin confirmar), WhatsApp 81 1627 6206, cuotas del nicho sin monto (2027 sin confirmar). Textos (pie + mensaje de INE + Lectura CEO): propuesta/esencial2_nicho_ene2027_textos.md.
- 2027-01-02: TEXTOS PERSONALIZADOS de la respuesta 2 Esencial + nicho (misma imagen esencial2_nicho_nogalar_ene2027) para la opción 1 de la bienvenida (pareja, pregunta de Legado sobre si lo decidieron juntos) y la opción 2 (papás: el hijo o la hija es el titular y los papás son usuarios sin costo, no firman; la quita protege al titular, no a los papás; la pregunta es si los papás o los hermanos ya lo saben). En propuesta/esencial2_nicho_ene2027_textos.md.
- 2027-01-02: FORMATO ENERO 2027 CAPILLAS MARIANAS Universal Pro 2+1 (826885) vs Premier Pro 2+1 (826890), misma oferta (3 servicios + 33.33%): imagen propuesta/marianas_2mas1_universal_premier_ene2027 (.html/.png/.jpg; generador gen_marianas_2mas1_ene2027.py). Encabezado solo "Enero 2027", 2 columnas con 6 formas cada una desde lista, Premier destacado como lujo completo + Multiplaza (red de 24 agencias Gayosso en México) + Sala Premier 60, certificado con TDC. Textos (pie, diferencia entre categorías: $1,153 vs $873 por servicio al mes, INE, Lectura CEO): propuesta/marianas_2mas1_ene2027_textos.md. Uso: respuesta 3 de la bienvenida y leads de Marianas.
- 2027-01-02: OFERTA COMERCIAL DE GERENCIA ENERO 2027 (láminas "Oferta Comercial 150 años") registrada en propuesta/capturas_enero_2027.md, que además es el CONTROL DE CAPTURAS (confirmadas vs faltantes; actualizarlo con cada captura nueva). Puntos clave: listas 2027 por servicio Esencial $50,350 / Universal $64,900 / Premier $85,750, iguales en Nogalar y Marianas; 1 servicio 10%, 2 servicios 20%, 3 = Esencial 20% y Universal/Premier 3x2, 4 = Esencial 20% y Universal/Premier 30%; rebajas débito 3%, crédito 8%, enganche 15%, contado 20%. REGLA NUEVA: 4 servicios Universal/Premier = un contrato al 30% (sale más barato que 3x2 + 1). Integrales: nicho 15/25/25/30% según 1–4 servicios (confirmar vs el 30% de la captura), jardín privado 7/9/11/12%; rebaja extra por enganche de 30% o más en D012/DD12/D024/DD24. CERTIFICADO VACACIONAL 2027: se otorga con crédito a 36 y 48 meses, MSI, enganche y CONTADO (antes sin confirmar); nunca débito ni renegociaciones; lámina dice reserva desde 1-abr-2027 y viaje hasta 31-jul-2027 (confirmar). Imágenes esencial2_nicho_nogalar_ene2027 y marianas_2mas1_universal_premier_ene2027 y sus textos actualizados: certificado con crédito 36/48, enganche o contado. Esquema de PEIS (bonos) compartido: NO se guarda en el repo.
- 2027-01-02: UBICACIÓN NOGALAR ENERO 2027: propuesta/ubicacion_nogalar_ene2027 (.html/.png/.jpg), hecha a partir de ubicacion_nogalar_dic. Encabezado fijo "Enero 2027" (sin fecha del día); foto real del letrero Capillas Marianas San Nicolás de los Garza ("Busque este letrero sobre Av. Nogalar Sur") en lugar del render; sin "abre en diciembre" (apertura sin fecha confirmada); folio con correo e INE, en ese orden; visitas con cita y folio, sin horario fijo; mapa, QR con el pin exacto y referencias sin cambios.
- 2027-01-02: MENSAJE A CLIENTES DE CAPILLAS MARIANAS que preguntan si pueden usar Nogalar: propuesta/mensaje_clientes_marianas_nogalar.md (difusión: revisar en la carátula la palabra Multiplaza y mandar foto tapando la tarjeta; 2A sí es Multiplaza; 2B Esencial/Universal: mejora a Premier pagando diferencia, monto a confirmar en oficina, o plan nuevo de preventa Nogalar para otros familiares). La mejora es cambio de paquete: SIN certificado vacacional. Fotos de contratos de clientes no se guardan.
