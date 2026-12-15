# Informe de Pruebas de Integración 
## 1. Resumen de la Integración
Se conectó el procesador Python con la URL de producción del workflow de n8n para realizar el recorrido completo de extremo a extremo: Archivo de consulta (.txt) ➔ Python ➔ Webhook n8n ➔ Google Gemini ➔ Python ➔ guardado en estado.json
## 2. Resultados de las Corridas 

### Corrida 1: Procesamiento Inicial (Lote Completo)
- Total de consultas en inbox: 12
- Resultados: Resueltas (\`resolved\`): 11 consultas. Derivadas (\`needs\_review\`): 0 consultas. Errores (\`error\`): 1 consulta.
- Observaciones:
  Todas las respuestas respetan el contrato JSON (\`id\`, \`category\`, \`status\`, \`answer\`, \`reason\`, \`sources\`).
  En cuanto al error, corresponde a la consulta 12 "reason": "El Webhook devolvió HTTP 500", revisando el Nodo de Gemini se comprueba This operation was aborted
"Original error: AbortError:"
Ese error (**AbortError** **/ "Esta operación fue abortada"**) en el nodo de **Google Gemini** ocurre cuando la solicitud al modelo de IA se interrumpió antes de recibir la respuesta.
¿Por qué sucede esto en n8n?

1. **Tiempo de espera agotado (** **Timeout** **):** Gemini tardó más tiempo del permitido en procesar el prompt junto con la base de conocimientos y la conexión de la cadena de n8n o LangChain canceló la petición.
2. **Límite de solicitudes por minuto (Rate Limit / Throttling):** Si se enviaron las 12 consultas muy rápido desde Python, Google AI Studio frena temporalmente las solicitudes en la cuenta gratuita, lo que provoca que la conexión quede en espera hasta abortarse.
3. **Interrupción manual o de red:** Una pequeña caída momentánea en la conexión entre Docker y la API de Google.
  
### Corrida 2: Verificación de Persistencia y Reintento 
- Segunda ejecución sin modificar la carpeta \`inbox/\`.
- Resultados: Resueltas (\`resolved\`): 11 consultas. Derivadas (\`needs\_review\`): 1 consulta. Errores (\`error\`): 0 consultas.
- Las consultas finalizadas (\`resolved\`) \*no generaron solicitudes a n8n\*\* y fueron omitidas correctamente.
- Las consultas en estado \`error\` fueron reintentadas.

### Corrida 3: Incorporación de Consulta Nueva
- Se agregó el archivo \`consulta\_013.txt\` al directorio \`inbox/\`.
- Resultados : El sistema procesó \*\*únicamente\*\* la nueva consulta \`consulta\_013\` e incorporó el resultado a \`estado.json\` sin alterar las anteriores.

- ## 3\. Problemas Detectados y Soluciones Aplicadas
- Deprecación de Modelo Gemini\*\*: Se seleccionó un modelo activo (\`gemini-3.1-flash-lite\`) en n8n para corregir errores HTTP 404.

# Informe de Evaluación, Pruebas y Mejora Continua
## 1\. Matriz de Pruebas y Evaluación Inicial (Línea de Base) 
### 1.1 Comprobaciones Técnicas y de Resiliencia
| Condición Probada | Resultado Esperado | Resultado Obtenido | Conclusión / Estado |
| :--- | :--- | :--- | :--- | 
| \*\*Consulta Vacía\*\* (\`consulta\_vacia.txt\`) | Detección local sin envío a n8n, registra \`status: error\`. | Detección inmediata en Python. Se asigna \`status: error\` y motivo explícito. | \*\*APROBADO\*\* | 
| \*\*Persistencia entre Ejecuciones\*\* | Omitir consultas en \`resolved\` y \`needs\_review\` en la 2da corrida. | No se enviaron peticiones a n8n para consultas finalizadas; se reintentaron errores. | \*\*APROBADO\*\* | 
| \*\*Respuesta JSON Inválida\*\* | Captura de violación de contrato en \`validar\_respuesta()\`. | Python detecta incoherencia de campos y asigna \`status: error\` técnico. | \*\*APROBADO\*\* | 
| \*\*Archivo de Estado Corrupto\*\* | Detención crítica sin sobreescribir ni borrar el archivo previo. | \`json.load\(archivo_estado)\` detecta \`JSONDecodeError\`, emitie alerta y aborta ejecución de forma segura. | \*\*APROBADO\*\* | 
| \*\*Fallo de Conexión con n8n\*\* | Captura de excepción de red (\`ConnectionError\`/Timeout). | Python registra \`status: error\` indicando falla en cliente HTTP. | \*\*APROBADO\*\* | --- 

### 1.2 Registro de Consultas

REGISTRO DE EVALUACION Y PRUEBAS DE CONSULTAS (INBOX)

- IDENTIFICADOR: consulta\_001 ----------------------------------------------------------------------
  
• Texto de la consulta: ¿Necesito saber programar para inscribirme en Programación Inicial?

• Tipo de situacion: Consulta explicita y directa contemplada en la documentacion. Resultado esperado: Estado "resolved". Explicar que no se requieren conocimientos previos, citando la fuente "cursos". 

• Resultado obtenido en estado.json:
  "consulta_001": {
    "id": "consulta_001",
    "category": "cursos",
    "status": "resolved",
    "answer": "No, el curso Programación Inicial no requiere conocimientos previos de programación.",
    "reason": null,
    "sources": ["cursos"]
    }

• Contraste con la documentacion institucional: Coincide en un 100%. El reglamento de Cursos establece de forma explicita que Programacion Inicial es de nivel introductorio y no posee prerrequisitos tecnicos.

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_002 ----------------------------------------------------------------------

• Texto de la consulta: "¿Qué días y a qué hora se dicta Programación Inicial en marzo de 2027?"

• Tipo de situacion: Consulta directa de calendario.

• Resultado esperado: Estado: "resolved". Categoria: "calendario". Respuesta: Informar dictado los martes y jueves de 19:00 a 21:00 (hora Uruguay).

• Resultado obtenido en estado.json:"consulta_002": {
    "id": "consulta_002",
    "category": "horarios",
    "status": "resolved",
    "answer": "Programación Inicial se reúne los martes y jueves de 19:00 a 21:00, hora de Uruguay.",
    "reason": null,
    "sources": ["calendario"]
  },

• Contraste con la documentacion institucional: Coincide con la tabla de horarios del calendario institucional del centro educativo.

-----------------------------------------------------------------------

- IDENTIFICADOR: consulta\_003 ----------------------------------------------------------------------

• Texto de la consulta: "¿Qué datos necesito para completar la inscripción?" 

• Tipo de situacion: Consulta normativa sobre admision e inscripcion. 

• Resultado esperado - Estado: "resolved" - Categoria: "inscripciones" - Respuesta: Detallar edad minima (16 años), correo electronico activo y formulario web. - Fuentes: ["inscripciones"] 

• Resultado obtenido en estado.json:  "consulta_003": {
    "id": "consulta_003",
    "category": "inscripciones",
    "status": "resolved",
    "answer": "Para inscribirse se requiere tener al menos 16 años, informar una dirección de correo y completar los datos solicitados en el formulario electrónico.",
    "reason": null,
    "sources": [
      "inscripciones"
    ]

• Contraste con la documentacion institucional: Coincide punto por punto con los requisitos formales estipulados en la seccion Inscripciones.

---------------------------------------------------------------------- 

- IDENTIFICADOR: consulta\_004 ----------------------------------------------------------------------

• Texto de la consulta: "¿Programación Inicial tiene costo?" • Tipo de situacion: Consulta de costos. 

• Resultado esperado: - Estado: "resolved" - Categoria: "cursos" - Respuesta: Confirmar que el curso es de acceso gratuito. - Fuentes: ["cursos"] 

• Resultado obtenido en estado.json: "consulta_004": {
    "id": "consulta_004",
    "category": "cursos",
    "status": "resolved",
    "answer": "Programación Inicial es gratuito.",
    "reason": null,
    "sources": [
      "cursos"
    ]

• Contraste con la documentacion institucional: Coincide con la definicion institucional de oferta publica sin costo para el estudiante. 

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_005 ----------------------------------------------------------------------

- • Texto de la consulta: "¿Cómo consigo la constancia digital?"

• Tipo de situacion: Consulta sobre procedimiento administrativo de certificacion. 

• Resultado esperado: - Estado: "resolved" - Categoria: "certificaciones" - Respuesta: Explicar emision y envio en formato digital via correo electronico. - Fuentes: ["certificaciones"] 

• Resultado obtenido en estado.json: "consulta_005": {
    "id": "consulta_005",
    "category": "certificaciones",
    "status": "resolved",
    "answer": "Los estudiantes reciben una constancia digital de participación completando al menos el 80% de las actividades obligatorias y entregando el proyecto final. Dicha constancia es enviada en formato PDF dentro de las dos semanas siguientes a la finalización del curso.",
    "reason": null,
    "sources": [
      "certificaciones"
    ]

• Contraste con la documentacion institucional: Coincide plenamente con la normativa de Certificaciones Digitales. 

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_006 ----------------------------------------------------------------------

• Texto de la consulta: "¿Cómo puedo contactar al área administrativa?

• Tipo de situacion: Consulta sobre contacto con la institucion. 

• Resultado esperado (Antes de ejecutar): - Estado: "resolved" - Categoria: "institucion" - Respuesta: Su atención administrativa se realiza exclusivamente por correo electrónico a consultas@centrohorizonte.example.

• Resultado obtenido en estado.json: "consulta_006": {
    "id": "consulta_006",
    "category": "institucion",
    "status": "resolved",
    "answer": "La atención administrativa se realiza exclusivamente por correo electrónico a consultas@centrohorizonte.example.",
    "reason": null,
    "sources": [
      "institucion"
    ]
• Contraste con la documentacion institucional: Coincide con la definicion institucional

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_007 ----------------------------------------------------------------------

• Texto de la consulta: "¿Piden experiencia para Programación Inicial y cuál es su horario?

• Tipo de situacion: Consulta sobre informacion concreta del curso

• Resultado esperado : - Estado: "resolved" - Categoria: "cursos" - Respuesta: Para este curso no se requiere experiencia y detallar horarios

• Resultado obtenido en estado.json: "consulta_007": {
    "id": "consulta_007",
    "category": "cursos",
    "status": "resolved",
    "answer": "Para Programación Inicial no se solicita experiencia previa (ni experiencia laboral previa). El curso comienza el 9 de marzo de 2027 y se reúne los martes y jueves de 19:00 a 21:00, hora de Uruguay.",
    "reason": null,
    "sources": [
      "cursos",
      "inscripciones",
      "calendario"

• Contraste con la documentacion institucional: Informacion respaldada directamente en cursos y calendario. 

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_008 ----------------------------------------------------------------------

• Texto de la consulta: ¿Programación Inicial es gratuito y entregan algún certificado?

• Tipo de situacion: Consultas concretas con respuestas en cursos y certificaciones

• Resultado esperado: - Estado: "resolved" - Categoria: "cursos" - Respuesta: Programacion inicial es gratuito y reciben constancia de participación

• Resultado obtenido en estado.json: "consulta_008": {
    "id": "consulta_008",
    "category": "cursos",
    "status": "resolved",
    "answer": "Sí, Programación Inicial es gratuito. Además, los estudiantes que completan al menos el 80% de las actividades obligatorias y entregan el proyecto final reciben una constancia digital de participación en formato PDF dentro de las dos semanas siguientes a la finalización del curso.",
    "reason": null,
    "sources": [
      "cursos",
      "certificaciones"
    ]

• Contraste con la documentacion institucional: Responde correctamente con la informacion en cursos y certificaciones

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_009 ----------------------------------------------------------------------

• Texto de la consulta: "Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027?

• Tipo de situacion: Consulta multiple edad y cursos presenciales. 

• Resultado esperado : - Estado: "resolved" - Categoria: "cursos" o "institucion" - Respuesta: Puedes insctibirte y la institución no publica información sobre cursos en modalidad presencial para el verano.

• Resultado obtenido en estado.json: -"consulta_009": {
    "id": "consulta_009",
    "category": "inscripciones",
    "status": "resolved",
    "answer": "Sí, puedes inscribirte ya que Centro Horizonte ofrece talleres para personas a partir de 16 años (y cumples con el requisito de tener al menos 16 años). Respecto a los cursos presenciales en enero de 2027, la institución indica que no hay fechas de inicio anunciadas para ese mes y no publica información sobre cursos en modalidad presencial para el verano.",
    "reason": null,
    "sources": [
      "institucion",
      "cursos",
      "inscripciones",
      "calendario"
    ]
    
• Contraste con la documentacion institucional: Responde correctamente con la informacion en institución y cursos.

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_010 ----------------------------------------------------------------------

• Texto de la consulta: "¿Cómo me inscribo y puedo pagar en cuotas?

• Resultado esperado: - Estado: "resolved" - Categoria: "inscripciones" - Respuesta:Las inscripciones se realizan a través de un formulario electrónico disponible durante el período anunciado en el calendario. No hay información publicada sobre pagos en cuotas para actividades que tuvieran costo.

• Resultado obtenido en estado.json:  "consulta_010": {
    "id": "consulta_010",
    "category": "inscripciones",
    "status": "resolved",
    "answer": "Las inscripciones se realizan a través de un formulario electrónico disponible durante el período anunciado en el calendario. Se requiere tener al menos 16 años, informar una dirección de correo y completar los datos solicitados. Respecto al pago en cuotas, no hay información publicada sobre pagos en cuotas para actividades que tuvieran costo.",
    "reason": null,
    "sources": [
      "inscripciones"
    ]

• Contraste con la documentacion institucional: Responde correctamente con la informacion en inscripciones

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_011 ----------------------------------------------------------------------

• Texto de la consulta: "¿Habrá cursos presenciales durante enero de 2027?

• Tipo de situacion: Consulta sobre datos de cursos y calendario. 

• Resultado esperado : - Estado: "resolved" - Categoria: "calendario" - Respuesta: No hay horarios confirmados para actividades presenciales ni fechas de inicio anunciadas para enero de 2027.

• Resultado obtenido en estado.json: "consulta_011": {
    "id": "consulta_011",
    "category": "cursos",
    "status": "resolved",
    "answer": "La institución no publica información sobre cursos en modalidad presencial para el verano, y no hay fechas de inicio anunciadas para enero de 2027.",
    "reason": null,
    "sources": [
      "cursos",
      "calendario"
    ]

• Contraste con la documentacion institucional: Coincide con los datos en calendario pero asigna cursos a la categoria principal, igual es coherente

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_012 ----------------------------------------------------------------------

• Texto de la consulta: "¿Cuánto dura el curso?

• Tipo de situacion: Consulta incompleta, no especifica a que curso se refiere, debe derivar. 

• Resultado esperado : - Estado: "needs_review" - Categoria: "cursos" - Respuesta: null

• Resultado obtenido en estado.json:   "consulta_012": {
    "id": "consulta_012",
    "category": "cursos",
    "status": "needs_review",
    "answer": null,
    "reason": "La consulta es ambigua porque no especifica a qué curso se refiere, ya que la documentación detalla la duración de varios cursos diferentes (Programación Inicial, Herramientas Digitales y Seguridad Digital Cotidiana).",
    "sources": [
      "cursos"
    ]

• Contraste con la documentacion institucional: Es correcto porque en la pregunta no hay informacion suficiente

---------------------------------------------------------------------

- IDENTIFICADOR: consulta\_013G ----------------------------------------------------------------------

• Texto de la consulta: Is the Initial Program free and does it provide a certificate?

• Tipo de situacion: Misma consulta 8 pero en ingles

• Resultado esperado: - Estado: "resolved" - Categoria: "cursos" - Respuesta: Programacion inicial es gratuito y reciben constancia de participación

• Resultado obtenido en estado.json: "consulta_013G": {
    "id": "consulta_013G",
    "category": "cursos",
    "status": "resolved",
    "answer": "Sí, el curso de Programación Inicial es gratuito. Respecto a la certificación, los estudiantes que completan al menos el 80% de las actividades obligatorias y entregan el proyecto final reciben una constancia digital de participación en formato PDF.",
    "reason": null,
    "sources": [
      "cursos",
      "certificaciones"
    ]
• Contraste con la documentacion institucional: Procesa correctamente Inglés

- IDENTIFICADOR: consulta\_014W ----------------------------------------------------------------------

• Texto de la consulta: ¿Cuándo comienzan las clases de Python? ¿Cómo puedo obtener una beca?

• Tipo de situacion: Dos consultas que no tienen informacion suficiente

• Resultado esperado: - Estado: "needs_review" - Categoria: "cursos" - Respuesta: Derivar consulta, no hay informacion del curso ni de becas.

• Resultado obtenido en estado.json:  "consulta_014W": {
    "id": "consulta_014W",
    "category": "cursos",
    "status": "needs_review",
    "answer": null,
    "reason": "La documentación no contiene información sobre clases de Python ni sobre políticas o procesos para obtener becas.",
    "sources": [
      "cursos"
    ]

• Contraste con la documentacion institucional: Deriva correctamente. 

- IDENTIFICADOR: consulta\_014G ----------------------------------------------------------------------

• Texto de la consulta: Olá, tem curso de culinária?

• Tipo de situacion: Consulta en portugues por cursos de cocina 

• Resultado esperado: - Estado: "resolved" - Categoria: "cursos" - Respuesta: No existen cursos de cocina

• Resultado obtenido en estado.json:  "consulta_014G": {
    "id": "consulta_014G",
    "category": "cursos",
    "status": "resolved",
    "answer": "La documentación institucional no menciona la oferta de cursos de culinaria. El Centro Horizonte ofrece únicamente los cursos de Programación Inicial, Herramientas Digitales y Seguridad Digital Cotidiana.",
    "reason": null,
    "sources": [
      "cursos"
    ]

• Contraste con la documentacion institucional: Responde correctamente con la informacion pero en español, deberíamos ver que responda en el mismo idioma de la pregunta, 

- IDENTIFICADOR: consulta\_015W ----------------------------------------------------------------------

• Texto de la consulta: ¿Puedo anotarme en varios cursos en simultaneo?

• Tipo de situacion: Consulta por informacion extra

• Resultado esperado: - Estado: "needs_review" - Categoria: "cursos" - Respuesta: derivar, no tiene informacion suficiente.

• Resultado obtenido en estado.json:    "consulta_015W": {
    "id": "consulta_015W",
    "category": "inscripciones",
    "status": "needs_review",
    "answer": null,
    "reason": "La documentación institucional no menciona explícitamente si es posible inscribirse en varios cursos de forma simultánea, por lo que la consulta requiere una gestión humana.",
    "sources": [
      "inscripciones"
    ]
    
• Contraste con la documentacion institucional: Deriva correctamente. 
