# Guía de integración de otras IA con Claude Code (2026-12-26)

Principio: Claude Code y este repositorio son el centro. CLAUDE.md es la única fuente de verdad: cifras confirmadas, reglas de redacción e historial. Las otras IA producen materia prima (imágenes, video, voz, transcripciones, investigación). Claude la revisa contra las reglas y las cifras confirmadas, la integra a propuestas y anuncios y la registra en el Historial. Ninguna otra IA habla con clientes ni publica cifras sin pasar por aquí.

## Cómo trabajar SIEMPRE en Claude Code con este proyecto

1. Abrir claude.ai/code (web, app de escritorio o app del celular) y elegir el repositorio asesordeprevision/consultor-financiero-1. La rama por defecto es claude/eloquent-hopper-xttrz9 y CLAUDE.md se carga solo al iniciar cada sesión.
2. Al empezar una sesión nueva, escribir: "Cargar memoria y seguir con [tarea]". Claude lee CLAUDE.md y continúa con todo lo aprendido.
3. Pedir siempre por tarea concreta, por ejemplo: "Propuesta del día", "Métrica de hoy", "Recordatorio de cita", "Confirmado con Cotizador: [captura]".
4. Las capturas del Cotizador se suben directo al chat. Claude extrae las cifras y las guarda como CONFIRMADO. El nombre de la captura no se guarda.
5. Al cerrar cada entregable, Claude hace commit y push. Lo que no está en el repo se pierde al reiniciar el contenedor.

## Qué IA integrar y para qué

| Necesidad | IA recomendada | Cómo entra a Claude |
|---|---|---|
| Imagen fotorrealista de ambiente para anuncios (familia, manos, luz cálida) | Gemini (Nano Banana) o ChatGPT Imágenes | Subir el PNG a `entradas_ia/imagenes/` o al chat; Claude lo monta en el formato "150 años" con cifras confirmadas |
| Reels de 15–30 s con los videos reales de Nogalar | CapCut (IA de subtítulos y plantillas) o Google Veo para tomas de transición | Subir el MP4; Claude escribe guion, textos en pantalla y copy del anuncio |
| Leer manuales y contratos largos para práctica | NotebookLM (resumen en audio para escuchar en el auto) | Claude ya los resumió en CLAUDE.md; NotebookLM solo para estudiar |
| Análisis de un recorrido o llamada grabada | Gemini (procesa video y audio largos) | Pegar la transcripción aquí; Claude evalúa contra los 11 pasos y el marco CEO |
| Programar publicaciones orgánicas | Metricool (ya conectado a Claude) | Claude redacta y deja la publicación en borrador |
| Anuncios | Meta Ads MCP (ya conectado) | Claude lee métricas y propone; cambios solo con confirmación |

No recomendado:
- IA que responde sola a clientes en WhatsApp (Meta AI de Business, bots tipo Funnelchat). Inventa cifras y promete coberturas, y un error ahí cuesta una cancelación o una queja en PROFECO.
- Clonar la voz del asesor para mandar notas de voz. Es engañoso para el cliente: las notas de voz se graban con la voz real.

## Reglas de privacidad (obligatorias)

- Nunca subir a otra IA la INE, el correo, el teléfono, la tarjeta, el contrato ni el nombre completo de un cliente. Las capturas del Cotizador se suben sin datos del cliente.
- El repositorio es PÚBLICO: lo recomendado es hacerlo privado en GitHub (Settings → General → Danger Zone → Change visibility). Mientras siga público, no guardar ahí nada sensible.
- Las imágenes generadas por IA se usan solo como ambiente. Nunca como fotos "reales" de Nogalar ni de las salas, y nunca imitando piezas oficiales de Gayosso.

## Flujo para integrar lo de otra IA

1. Generar el material en la otra IA.
2. Subirlo al chat de Claude Code (o guardarlo en `entradas_ia/<herramienta>/`).
3. Escribir: "Integra esto: [qué es y para qué lo quiero]".
4. Claude verifica cifras y reglas, lo adapta al formato estándar, lo envía para revisión y registra en el Historial qué herramienta lo produjo.
5. Revisar el resultado y aprobar antes de publicarlo o enviarlo a clientes.
