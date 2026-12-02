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
