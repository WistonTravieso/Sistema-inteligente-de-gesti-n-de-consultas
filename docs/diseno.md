# Diseño de la solución

## Problema y alcance

Gestion de consultas sobre cursos, inscripciones, horarios y constancias de un centro educativo. Se necesita distinguir qué consultas pueden responderse con la información disponible y cuáles requieren intervención humana.

El sistema de gestión de consultas distribuye sus responsabilidades en tres componentes principales (Python, n8n y Gemini) que se comunican de manera desacoplada y robusta mediante HTTP y JSON. El sistema leerá consultas desde archivos de texto, utilizará documentación institucional para responderlas o derivarlas a revisión humana y conservará los resultados entre ejecuciones.

## Recorrido de una consulta

## 🏛️ Arquitectura General

```
[Archivos .txt en inbox/] ➔ [Procesador Python] ➔ (HTTP POST Webhook) ➔ [n8n Workflow en Docker]
                                                                                ↓
                                                                  [Consulta Base de Conocimiento]
                                                                                ↓
                                                                     [Google Gemini API]
                                                                                ↓
[Resultados en JSON] ⬅ [Procesador Python] ⬅ (HTTP Response JSON) ⬅ [Respond to Webhook]

```


1. **Procesador Python (Fuera de Docker):** Lee los archivos `.txt` de consultas, los envía por HTTP al Webhook de n8n, gestiona excepciones (caídas de red, timeout, respuestas inválidas) y guarda/actualiza el estado de cada consulta en un archivo `.json` local.

2. **Workflow n8n (En Docker 2.46.5):** Recibe la consulta mediante un nodo **Webhook**, lee la documentación institucional montada en modo solo lectura, evalúa la consulta con **Gemini** (`gemini-3.5-flash-lite`) y responde mediante **Respond to Webhook** respetando el contrato JSON de `especificacion_tecnica.md`.

3. **Criterio de IA (Gemini):**
  * **Responder:** Si la documentación institucional contiene la información exacta y fundamentada.
  * **Derivar a revisión humana:** Si la documentación no contiene la información suficiente, la consulta es ambigua o sobrepasa los límites institucionales.

## Decisiones

Justifiquen estado, clasificación, fundamentación, persistencia y errores. Registren alternativas consideradas.

Expliquen cómo aplicarán la política de estados del proyecto ante:
Una consulta que puede responderse con la documentación.
Una consulta ambigua o sin información suficiente.
Una consulta con varias preguntas, de las cuales solo algunas pueden responderse.
Un fallo técnico durante el procesamiento.

## 🚦 Política de Estados

* **`RESPONDIDA`** (`requiere_revision_humana: false`): La consulta se responde con la información explícita de `knowledge_base.md`.
* **`DERIVADA`** (`requiere_revision_humana: true`): Consultas ambiguas, incompletas, múltiples con cobertura parcial o fuera del reglamento.
* **`ERROR`** (`requiere_revision_humana: true`): Fallos de comunicación HTTP, timeout o formateo JSON.


## Organización del trabajo

Relacionen actividades, responsabilidades y revisión entre integrantes.
-----------------------------------------------------------------------------------------------------------
(Organizar la info de arriba para que quede legible)

## Diseño del workflow de consultas

### Arquitectura

El workflow se diseñó mediante una secuencia de nodos, asignando a cada uno una responsabilidad específica:

1. **Webhook:** recibe las consultas enviadas por el procesador de Python mediante solicitudes HTTP POST.
2. **Read/Write Files from Disk:** recupera el documento institucional ubicado en `/files/knowledge/knowledge_base.md`.
3. **Extract from File:** extrae el contenido del archivo Markdown como texto.
4. **Basic LLM Chain:** incorpora el documento institucional, el identificador y la pregunta al contexto del modelo.
5. **Google Gemini Chat Model (subnodo):** interpreta, clasifica y determina si la consulta puede responderse o requiere revisión humana.
6. **Structured Output Parser (subnodo):** establece la estructura y los tipos de datos de la respuesta generada por Gemini mediante JSON Schema.
7. **Respond to Webhook:** devuelve el resultado al componente que realizó la solicitud.

### Decisiones técnicas

Se seleccionó el método HTTP POST para garantizar la compatibilidad con la función `call_n8n()` proporcionada por el archivo `http_client.py`, encargada de establecer la comunicación entre Python y n8n.

Se utilizó la operación Extract From Text File porque la documentación institucional se encuentra en formato Markdown. El formato del documento de entrada es independiente del formato JSON requerido para la respuesta.

Se decidió incorporar el documento institucional completo al contexto del modelo, tal como establece la consigna, restringiendo las respuestas al contenido de dicha documentación.

### Diseño del prompt

Se decidió separar el prompt en dos componentes:

1. **System Message:** contiene el rol del modelo, la política de respuesta, las restricciones y el contrato JSON.
2. **User Message:** incorpora dinámicamente el documento institucional, el identificador y la consulta recibida.

Esta separación permite mantener las instrucciones institucionales fijas, mientras que los datos de entrada varían en cada ejecución del workflow.

### Estructuración de la respuesta

Se optó por utilizar Structured Output Parser mediante la opción Define using JSON Schema, adaptando el ejemplo proporcionado por n8n a los seis campos establecidos en el contrato de respuesta.

Se decidió mantener un esquema básico para evitar complejidad innecesaria, dado que las restricciones específicas también están contempladas en el prompt y en la validación del procesador Python.

En el nodo Respond to Webhook se utilizó la expresión `{{ $json.output }}` para extraer únicamente el objeto JSON generado, evitando devolver estructuras adicionales que no forman parte del contrato de respuesta.

### Publicación e integración con Python

Se decidió utilizar la URL de producción del Webhook para permitir que Python envíe consultas sin necesidad de activar manualmente la escucha del workflow.

El workflow fue publicado y se configuró la URL de producción en el archivo `config.json`.

Las pruebas iniciales realizadas desde PowerShell fueron satisfactorias, tanto para una consulta resuelta como para una derivada a revisión humana. Queda pendiente la verificación completa de la integración con Python.

