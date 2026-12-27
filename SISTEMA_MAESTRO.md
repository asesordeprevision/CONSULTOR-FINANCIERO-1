# Sistema Maestro · Asesor de Previsión Familiar Gayosso Monterrey

Este es el documento de entrada de todo el proyecto. Lo demás en `propuesta/` son piezas de este sistema.
Si algo choca, manda CLAUDE.md, que guarda las cifras y las reglas. Este archivo dice **qué se hace, en qué orden, con qué herramienta y cómo se mide**.

## 0. La idea en una frase

La venta consultiva es **diagnosticar antes de recetar**. El cliente no compra un ataúd ni una mensualidad. Compra que su familia no tenga que decidir ni pagar en el peor momento. Tu trabajo es entender su caso, recomendarle una sola solución que le quede, y hacer que decidir sea fácil y seguro.

Un vendedor tradicional presenta el producto y empuja el precio. Un asesor consultivo:
- pregunta primero;
- presenta solo lo que encaja;
- deja que el cliente elija entre dos opciones reales;
- lo acompaña después de la firma.

Los libros que estudiaste en ChatGPT dicen esto mismo con distintas palabras. Aquí cada libro quedó amarrado a la fase donde se usa.

## 1. El mapa: 6 fases, 11 pasos, 5 etiquetas

| Fase | Objetivo | Pasos del guion | Qué haces | Herramienta / archivo | Libro que la respalda | Etiqueta y mínimo |
|---|---|---|---|---|---|---|
| **1. Atraer** | Que la persona correcta escriba | — | Anuncio con oferta concreta, el precio "desde", un regalo tangible y una foto real de Nogalar, con botón a WhatsApp | Campaña FRÍA en Meta; imágenes en `propuesta/fria/` | Klarić (le habla a la mente que decide); los 5 resultados de la oferta | Costo por conversación de $9–13 |
| **2. Conectar y calificar** | Que conteste y te diga su caso | 1 Rapport, 2 Agenda | Bienvenida con la pregunta del Día D y 4 opciones (pareja / papás / 3 o más / nicho). Un mensaje, una idea, una pregunta | `embudo_whatsapp_etiquetas.md`, respuestas rápidas | Carnegie, Bettger | **1 Contestó** 50% · **2 Calificado** 60% |
| **3. Diagnosticar** | Saber motivo, personas, presupuesto y quién decide | 3 Sensibilizar, 4 Descubrimiento, 6 Compromiso monetario | Las 7 preguntas de gerencia, las 5 de detección del manual y el rango de mensualidad ($1,200 / $2,000 / $2,700) | `guion_venta_prevision.md` §3–4–6 | Brian Tracy, Chris Voss (preguntas calibradas) | Llenas las notas del perfilamiento |
| **4. Presentar** | Que valore antes de ver el número | 5 Vender el servicio, 7 Presentación | Desde precio de lista, máximo 2 o 3 opciones, CVB (característica → ventaja → beneficio) e imagen formato "150 años". En persona, el recorrido de 5 estaciones | Imágenes `propuesta/*_150_*`, `guion_ceo_whatsapp_recorrido.md`, `guia_cliente/` | Heller, Klarić, Alex Dey | **3 Folio** 25% (con el correo) · **4 Cita** 50% |
| **5. Resolver y cerrar** | Que decida con seguridad | 8 Objeciones, 9 Cierre | Escuchar, validar, preguntar, dar un dato y confirmar. Cierre por alternativa con 2 opciones reales. Luego folio, correo "Asegura hoy la paz del mañana" y firma electrónica | `practica_diaria_ceo.md` §5, `contrato_lo_que_debe_saber_cliente.md` | Voss, Sheehan, Tracy; Belfort solo por la estructura | **5 Firmó** 50% de las citas |
| **6. Acompañar y multiplicar** | Que no cancele y que te recomiende | 10 Evaluación, 11 Recomendados | Bienvenida en 4 mensajes con su kit, Anexo de Beneficiarios, evaluación del 1 al 10 dentro de los 5 días hábiles, y referidos el día de la firma y al mes | `kit_cliente/`, `anexo_beneficiarios_respuestas.md` | Bill Cates, Carnegie | Cancelaciones en 5 días = 0; 2–3 nombres por firma |

**Lo que se mide:**
- El indicador que manda es el **costo por CONTRATO**, que en noviembre fue de unos $1,131 de pauta por firma, no el costo por conversación.
- Las 5 etiquetas te dicen en qué fase se cae la venta.
- El tablero hace la cuenta sola: `propuesta/tablero/`, o la Hoja de cálculo en tu Drive.

## 2. Los 3 marcos CEO a lo largo de las fases

- **Día D** (operativo) abre la conversación en las fases 2 y 3. Pregunta tipo: "Si mañana pasara, ¿su familia sabría a quién llamar, qué elegir y con qué pagarlo?"
- **Legado** (familia) profundiza en las fases 3 y 4. Pregunta tipo: "¿Ya lo platicó con sus hijos?" o "¿Dónde le gustaría que su familia se reuniera a recordar?"
- **Patrimonio** (dinero) cierra en las fases 4 y 5, con precio congelado, sin intereses, la protección del titular y el costo de no decidir.

La regla es la misma en todo el proceso: **una pregunta abierta por mensaje**. La urgencia es solo de calendario. Nunca culpa, miedo, urgencia médica ni la palabra "seguro".

## 3. Reglas que no se negocian

- Trato de usted. Toda propuesta parte del precio de lista y solo lleva cifras confirmadas en el Cotizador. Las cifras derivadas se marcan "en folio".
- Antes de armar una propuesta, verifica la sede: Nogalar (FCN1/MIN1, claves 8272xx/8273xx) o Capillas Marianas (GCM8/MC26, claves 8268xx/82xxxx).
- Para la cita, pide primero el correo; la INE va después, para validar el folio y darle acceso. El folio no implica pago ni compromiso y respeta el precio solo dentro del mes.
- Toda propuesta menciona el **Anexo de Beneficiarios** y la liga de validación del asesor.
- Certificado vacacional: solo con tarjeta de crédito, "certificados limitados", con cuota de reservación desde $3,999.
- Premier Multiplaza se dice como "red de 24 agencias Gayosso en México".
- Solo se dicen de palabra y si el cliente pregunta: el costo de destape, el precio de la capilla y del sacerdote, la sala de extensión y lo que no incluye el plan.
- Explica la cuota anual del nicho y los 5 medios de pago **antes** de la firma. Es la queja que más provoca cancelaciones.
- Nunca pidas datos de tarjeta por WhatsApp. No guardes datos de clientes en el repositorio, porque es público.

## 4. Ritmo de trabajo

**Diario** (detalle en `practica_diaria_ceo.md`):
- 8:30, ensayo de 20 minutos del paso del día.
- 9:00, contestar los leads en menos de 15 minutos.
- 12:00, seguimiento a quien te dejó en visto.
- Recorridos según las citas.
- 19:00, actualizar el marcador y las etiquetas, y escribir una lección del día.

**Semanal (domingo):**
- Conteo de etiquetas: el usuario manda "conteo semana X" y se registra.
- El paso donde más se cayó la venta es el foco del lunes.
- Revisión del anuncio activo.

**Mensual (día 1):**
1. Capturas nuevas del Cotizador para las 3 categorías, el 2+1 y los nichos, de lista a contado. No se reutilizan cifras de otro mes.
2. Promoción oficial del mes y vigencia del folio.
3. Creativo y campaña del mes, con presupuesto e indicadores.
4. "Mi Fórmula Personal de Éxito": meta de contratos → citas → prospectos → conversaciones de Meta necesarias, calculada con tus porcentajes reales del mes anterior.
5. Cierre del mes anterior: gasto, conversaciones, contratos y costo por contrato.

## 5. Qué archivo abrir en cada momento

| Situación | Archivo |
|---|---|
| Llega un lead del anuncio | `embudo_whatsapp_etiquetas.md` (bienvenida y respuestas rápidas) + imagen del día `propuesta_nogalar_<fecha>` |
| Dejó en visto | `seguimiento_visto_16dic_ceo.md`, `seguimiento_ayer_21dic_ceo.md` |
| Pide comparar categorías | `mensajes_cliente_3categorias.md`, `guia_ceo_3categorias_asesor.md` |
| Pregunta qué dice el contrato | `contrato_lo_que_debe_saber_cliente.md` + imagen `contrato_lo_que_debe_saber_150` |
| Pregunta por beneficiarios | `anexo_beneficiarios_respuestas.md` |
| Recorrido en Nogalar o Marianas | `guion_ceo_whatsapp_recorrido.md`, `practica_diaria_ceo.md` §3, `guia_cliente/` |
| Objeción | `guion_venta_prevision.md` §8 + preguntas calibradas en `sistema_ceo_libros_importado.md` §2 |
| Aplicar a Brian Tracy (pirámide, beneficio clave, 6 pasos de objeción, cierres, sapo) | `propuesta/libros/brian_tracy_aplicado.md` |
| Firma y bienvenida | `firma_premier2mas1_resumen_contrato.md` (modelo) + `kit_cliente/` |
| Dato oficial de confianza | `web_gayosso_ceo.md` |
| Otras IA (imágenes, reels, estudio) | `guia_integracion_ia.md` |
| Medir | `tablero/` y el Historial de CLAUDE.md |

## 6. Plan para dominarlo: 6 semanas (del 5 de enero al 14 de febrero de 2027)

Cada semana tiene una fase en foco. El resto del proceso se sigue ejecutando igual. La lectura es corta, de 20 a 30 minutos diarios, y va junto con una práctica real y un entregable.

| Semana | Fase en foco | Lectura | Práctica diaria | Entregable del viernes | Se domina cuando… |
|---|---|---|---|---|---|
| 1 | Conectar y calificar | Carnegie (escuchar, interesarse) | Contestar los leads en menos de 15 minutos con la pregunta del Día D | 3 aperturas propias que te funcionaron | El 50% o más contesta la primera pregunta |
| 2 | Diagnosticar | Voss (preguntas calibradas, etiquetar emociones) | Hacer las 7 preguntas sin leerlas y resumir "¿lo entendí bien?" | Notas de perfilamiento completas de 10 prospectos | El 60% o más queda calificado |
| 3 | Presentar | Heller y Klarić | CVB de Ambivalente, Multiplaza y perpetuidad en 30 segundos cada uno; presentar desde lista en 90 segundos | Grabarte presentando una propuesta y corregir una frase | El 25% o más de los calificados da su correo |
| 4 | Objeciones | Sheehan y Voss | Contestar las 10 objeciones de `practica_diaria_ceo.md` §5 con escuchar, validar, preguntar, dato y confirmar | Tu banco de objeciones, con la respuesta que mejor te funcionó | El 50% o más de los folios llega a cita |
| 5 | Cierre | Tracy (cierre) | Cierre por alternativa en 5 versiones; resumir antes de cerrar | Tu guion de mesa en 10 minutos | El 50% o más de las citas firma |
| 6 | Acompañar y multiplicar | Bill Cates | Evaluación del 1 al 10 y pedir 3 nombres en cada firma | Lista de referidos contactados | Cero cancelaciones y referidos en cada firma |

Ensayo con Claude: escribe "**Práctica paso N, cliente: [perfil]**". Claude hace de cliente y al final te califica. El domingo de cada semana revisamos el conteo y ajustamos.

## 7. Cómo trabajar con Claude (frases que activan cada proceso)

| Qué necesitas | Escribe |
|---|---|
| Propuesta para un lead | "Propuesta [producto], [sede], [forma de pago]" + capturas del Cotizador |
| Confirmar cifras nuevas | Captura de lista M036 + la promoción. Claude verifica la sede y lo registra |
| Seguimiento | "Seguimiento a quien recibió [producto] y no contestó" |
| Objeción real | "El cliente dijo: '…'". Claude da la respuesta y la Lectura CEO |
| Firma | "Cliente contrata [producto] a [plazo] en [sede]". Claude da la bienvenida y el resumen del contrato |
| Métrica | "Métrica de hoy" o "conteo semana X" |
| Practicar | "Práctica paso N, cliente: [perfil]" |
| Material externo | "Integra esto: …" (manual, nota, otra IA). Claude filtra y guarda solo lo que sirve |

## 8. Lo que todavía falta construir del sistema

- El calendario operativo de enero 2027, con precios nuevos, campaña de enero y fecha de apertura de Nogalar.
- Leer antes de usar: *Vendiendo exitosamente*, *Vender sin vender* y *Neuroventas en previsión funeraria*.
- Pendientes de oficina que traban procesos:
  - DD12 frente a D012;
  - certificado con enganche, contado y 3 exhibiciones;
  - vigencia del folio en enero;
  - mejora de categoría pagando la diferencia;
  - límite de edad o salud para los usuarios.
