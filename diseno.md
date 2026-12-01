# Diseño de la solución

## Problema y alcance

Gestion de consultas sobre cursos, inscripciones, horarios y constancias de un centro educativo. Se necesita distinguir qué consultas pueden responderse con la información disponible y cuáles requieren intervención humana.

El sistema de gestión de consultas distribuye sus responsabilidades en tres componentes principales (Python, n8n y Gemini) que se comunican de manera desacoplada y robusta mediante HTTP y JSON. El sistema leerá consultas desde archivos de texto, utilizará documentación institucional para responderlas o derivarlas a revisión humana y conservará los resultados entre ejecuciones.

## Recorrido de una consulta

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

## Organización del trabajo

Relacionen actividades, responsabilidades y revisión entre integrantes.
