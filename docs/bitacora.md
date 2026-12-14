# Bitácora del equipo

## Fecha 01/12/2026

- Participantes: Juan Cabrera, Gabriela Rodríguez, Wiston Travieso

- Propósito de la sesión:
  + Crear un primer diseño que describa el recorrido de los datos, las responsabilidades de cada componente y posibles errores.
  + Organización de horarios de trabajo y roles.

- Creación de los documentos iniciales de arquitectura (`docs/diseno.md`) y bitácora de equipo (`docs/bitacora.md`).

- Próximos pasos y responsables:
  + Todo el equipo: Revisar, documentación, organizar archivos y parametrizar contenedores.

## Wiston Travieso:

### Sesión 2 / Día 1 — Inicialización de Archivos Base y Documentación
Actividades realizadas:
- Carga de Archivos Base del Proyecto
- Montaje de la estructura principal del repositorio (\`docs/\`, \`knowledge/\`, \`inbox/\`, \`resultados/\`, \`src/\`, \`tests/\`) a partir del starter kit y verificación del montaje de la base de conocimiento institucional en \`knowledge/knowledge\_base.md\`. 
- Elaboración del \`README.md\`\*\*: Creación de la guía de inicio del proyecto, detallando la arquitectura de 3 capas (Python ➔ n8n ➔ Gemini), prueba de los comandos de despliegue de infraestructura con Docker Compose, el mapa de archivos y la especificación explícita de la política de estados (\`RESPONDIDA\`, \`DERIVADA\`, \`ERROR\`).
- Consolidación de Documentos de Diseño y Bitacora\*\*: Formalización de \`docs/diseno.md\` y \`docs/bitacora.md\`, definiendo la matriz de responsabilidades, los estándares de codificación (UTF-8, biblioteca estándar de Python) y la política de cero credenciales en el repositorio.

Problemas para extraer el archivo y ejecutar docker en la carpeta equivocada, luego cree el contenedor con docker compose conecte gemini pero en mi cuenta no me quedan tokens, resolvimos avanzar con las de los compañeros.

Se utiliza IA para pulir la estructura del proyecto y comprender la politica de estados

## Juan Cabrera:

### Fecha 03 y 04/12/26 - Desarrollo y pruebas de processor.py

**responsable**: Juan Cabrera

- Primera sesión: 03/12 a las 22:00 -> 04/12 a las 00:00
- segunda sesión: 04/12 de 11:00 a 17:30

implementé "processor.py" para leer la configuración y recorrer los archivos .txt de inbox. Use el nombre de cada archivo sin extensión como identificador. agregue la carga y guardado de estados en JSON para omitir consultas finalizadas y volver a intentar las que quedaron en "error" en la siguiente ejecución

integré "call_n8n" que venia incluida como ayuda en el starter y también agregue la validación del contrato de respuesta. el procesador comprueba los campos obligatorios, el identificador, la categoria, el estado y las reglas de "answer", "reason" y "sources". si falla la validacion o la llamada, guarda el motivo con un identificador de la consulta.

**dificultades y correciones**: Al inicio, el aviso de consulta vacía aparecía con el identificador del archivo anterior. Movi "archivo.stem" al inicio del bucle para calcular el identificador antes de consultar el estado o registrar errores.

**pruebas**:Ejecuté el programa con estados de prueba y confirmé que omitía las consultas en `resolved` y `needs_review`. También probé el inbox vacío y un archivo de estado con una llave faltante. La revisión con un webhook simulado comprobó el guardado de respuestas completas, los errores técnicos y de validación, y el reintento en otra ejecución.

**Uso de IA.** Usé chatgpt como guía para escribir el código, interpretar errores de Python y preparar pruebas.

**Pendiente.** Configurar la URL del webhook del equipo, ejecutar una consulta real y comprobar en `estado.json` que se guarde la respuesta completa. Volver a ejecutar para confirmar que esa consulta se omite si quedó finalizada.

## Gabriela Rodríguez

### 03/12/2026 – Preparación y verificación del entorno local

Se comenzó con la lectura del archivo README.md, la guía de inicio y la especificación técnica del proyecto, con el objetivo de comprender los requisitos y preparar el entorno de trabajo.

#### 1. Preparación del entorno local

Se extrajo el archivo ZIP correspondiente al starter del proyecto. Para realizar este procedimiento, se consultó a una herramienta de inteligencia artificial.

Posteriormente, se inició y verificó el entorno Docker siguiendo las instrucciones de la guía de inicio, mediante los siguientes comandos:

docker compose up -d --wait
docker compose ps

Problema identificado: al ejecutar Docker Compose desde un directorio incorrecto, se obtuvo el siguiente mensaje de error:

no configuration file provided: not found

Solución aplicada: se accedió al directorio que contenía el archivo compose.yaml y se ejecutaron nuevamente los comandos, logrando iniciar correctamente el entorno.

#### 2. Configuración de n8n y credenciales

Se accedió a n8n de manera local, se creó una cuenta de usuario y se configuró la credencial de Google Gemini mediante una clave API.

#### 3. Verificación de la conexión con Gemini

Se creó un flujo de trabajo denominado workflow_centro_horizonte.json. Para comprobar el funcionamiento de la credencial, se configuró un workflow básico compuesto por los siguientes nodos:

- When Chat Message Received.

- Basic LLM Chain.

- Google Gemini Chat Model (subnodo).

Se envió el siguiente mensaje desde el chat de n8n:

"Hola, responder únicamente si la conexión con Gemini funciona".

Resultado: el modelo respondió correctamente, lo que permitió confirmar el funcionamiento de la credencial y la conexión con Gemini.

#### 4. Verificación de la versión de n8n y de la base de conocimiento

Se ejecutaron los siguientes comandos:

docker compose exec n8n n8n --version
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md

Resultados obtenidos:

- Versión de n8n: 2.46.5.

- Disponibilidad del archivo knowledge_base.md dentro del contenedor de n8n.

- Verificación de la ruta de acceso: /files/knowledge/knowledge_base.md.

#### 5. Cierre de la jornada

Se detuvo el entorno local mediante el siguiente comando:

docker compose stop

Balance de la jornada: se completó satisfactoriamente la preparación y verificación del entorno local, incluyendo el funcionamiento de Docker, n8n, la conexión con Gemini y la disponibilidad de la base de conocimiento institucional.

#### Observaciones y aspectos pendientes: se solicitaron las direcciones de correo electrónico de los integrantes del equipo con el propósito de incorporarlos como colaboradores en n8n. Queda pendiente investigar la viabilidad de esta funcionalidad en la instancia local utilizada.

## Gabriela Rodríguez

### 04/12/2026 – Continuación de la preparación del entorno y revisión de avances

#### 1. Reinicio del entorno local

Se inició nuevamente el entorno Docker mediante los siguientes comandos:

```bash
docker compose up -d --wait
docker compose ps
```

#### 2. Gestión de colaboradores en n8n

Se accedió nuevamente a n8n de manera local y, desde la sección Settings -> Users -> Invite, se agregaron las direcciones de correo electrónico de los integrantes del equipo.

Dificultad identificada: no se pudo confirmar si las invitaciones fueron efectivas ni si los integrantes del equipo disponen de permisos para editar el workflow.

#### Pendiente: comprobar si las invitaciones permiten a los compañeros acceder y editar el flujo de trabajo.

#### 3. Acceso al repositorio y revisión de avances

Se utilizó la terminal para clonar el repositorio de GitHub, acceder a los directorios del proyecto y revisar el código desarrollado por un compañero.

Se utilizaron los siguientes comandos:

```bash
cd $HOME
git clone epts.git
cd downloads
cd utec_integrador_starter_v0.3.0\utec_integrador_starter_v0.3.0\utec_integrador_starter
ls
cd Sistema-inteligente-de-gesti-n-de-consultas
ls
cd procesador-consultas
ls
cat processor.py
```

Se revisó el archivo processor.py con el objetivo de comprender su funcionamiento y determinar cómo se establecería la comunicación entre Python y n8n.

#### 4. Verificación de Python y Docker Compose

Se ejecutaron los siguientes comandos para verificar las versiones instaladas:

```bash
python --version
docker compose version
```

### Resultados obtenidos:

- Python: `3.15.2`.
- Docker Compose: `v5.5.1`.

Se comprobó que ambas herramientas se encontraban disponibles en el entorno local.

#### Actividad pendiente: integrar Python con n8n mediante la incorporación de la URL del webhook en el archivo config.json.

---

### 05/12/2026 – Construcción del workflow de consultas

#### 1. Diseño inicial del workflow

Se comenzó con la construcción del flujo de trabajo en n8n, incorporando los siguientes nodos:

```text
Webhook → Read/Write Files from Disk → Extract from File
```

### Configuración y función de los nodos:

- Webhook: permite iniciar el flujo de trabajo al recibir una solicitud HTTP.
- Read/Write Files from Disk: permite leer y recuperar el archivo institucional almacenado en el disco. Se configuró el parámetro File(s) Selector con la ruta /files/knowledge/knowledge_base.md.
- Extract from File: permite extraer el contenido del documento institucional para su posterior procesamiento.

#### 2. Dificultades encontradas y soluciones aplicadas

### Dificultad 1: configuración del nodo Extract from File

Inicialmente, se seleccionó la operación Extract From JSON, debido a que se interpretó que, como la consigna solicitaba devolver una respuesta en formato JSON, debía utilizarse dicha operación.

Uso de inteligencia artificial: se consultó a la IA para comprender el funcionamiento del nodo y se identificó que se estaba confundiendo el formato de entrada con el formato de salida.

### Solución aplicada: se seleccionó la operación Extract From Text File, debido a que el documento institucional tiene extensión ".md"(Markdown). El formato JSON deberá generarse posteriormente a partir de la respuesta de Gemini.

### Dificultad 2: configuración del nodo Webhook

Inicialmente, se configuró el método HTTP como "GET". Al intentar ejecutar el flujo, se observó que permanecía esperando una solicitud HTTP.

Se revisó el archivo http.client.py, que, según el README.md, es el encargado de establecer la comunicación entre Python y n8n mediante HTTP.

Al analizar el código, se identificó que la función call_n8n() envía los datos en formato JSON mediante el método "POST".

Por lo tanto, mantener el Webhook configurado exclusivamente con GET generaría una incompatibilidad al conectar Python con n8n, impidiendo el inicio del flujo y la ejecución de los nodos posteriores.

### Solución: se configuró el método HTTP del nodo Webhook como "POST".

Para realizar la verificación, se ejecutó el siguiente comando:

```powershell
Invoke-RestMethod http://localhost:5678/webhook-test/centro-horizonte Post
```

Resultado registrado: se realizó la verificación del funcionamiento del Webhook.

---

### 06/12/2026 – Continuación del desarrollo del workflow de consultas

#### 1. Incorporación de nuevos nodos

Se continuó con la construcción del workflow, incorporando los nodos necesarios para el procesamiento de las consultas mediante inteligencia artificial y la devolución de las respuestas.

La estructura del flujo quedó conformada de la siguiente manera:

```text
Webhook
    ↓
Read/Write Files from Disk
    ↓
Extract from File
    ↓
Basic LLM Chain (subnodo: Gemini)
    ↓
Respond to Webhook
```

Se utilizó el nodo "Basic LLM Chain" para definir el prompt que procesará el modelo Gemini y establecer las instrucciones para la generación de las respuestas.

Asimismo, se incorporó el nodo "Respond to Webhook", que permite personalizar las respuestas a las solicitudes entrantes y trabaja en conjunto con el nodo Webhook.

#### 2. Diseño del prompt inicial

Se diseñó un primer prompt para el nodo Basic LLM Chain:

```text
Responde la consulta utilizando exclusivamente la información del siguiente documento institucional.

Documento institucional:
{{ $json.data }}

Identificador de consulta:
{{ $('Webhook').item.json.body.id }}

Pregunta:
{{ $('Webhook').item.json.body.question }}

Si no encuentras información suficiente en el documento, indícalo. No inventes información
```

Las expresiones utilizadas se incorporaron arrastrando los datos desde el panel de entrada (Input) hasta el campo correspondiente al prompt.

**Función de las expresiones utilizadas:**

- `{{ $json.data }}`: recupera la información del documento institucional.
- `{{ $('Webhook').item.json.body.id }}`: recupera el identificador de la consulta.
- `{{ $('Webhook').item.json.body.question }}`: recupera la pregunta que debe procesar Gemini.

#### 3. Primera prueba de funcionamiento del workflow

Se activó la opción `Listen for test event` en el nodo Webhook.

Posteriormente, se ejecutó el siguiente comando desde la terminal:

```powershell
irm http://localhost:5678/webhook-test/centro-horizonte -Method Post -ContentType "application/json" -Body '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
```

Uso de inteligencia artificial: se consultó a la IA sobre la estructura del comando `irm` en la terminal para realizar pruebas del workflow de n8n. Esto permitió comprender cómo enviar una solicitud HTTP mediante el método `POST`, incorporando el identificador y la pregunta en formato JSON.

Resultado obtenido: la ejecución funcionó correctamente desde el punto de vista técnico. Sin embargo, la respuesta generada no cumplió con el contrato de respuestas establecido en la consigna.

#### 4. Identificación de limitaciones y ajustes del workflow

A partir de la primera prueba, se identificaron dos aspectos que requerían modificaciones.

### Dificultad 1: contenido del prompt:

El prompt inicial no contemplaba todas las políticas de respuesta institucional establecidas en la consigna.

### Solución aplicada: se reformuló el prompt con ayuda de la inteligencia artificial, separando las instrucciones permanentes de los datos dinámicos:

- System Message: instrucciones permanentes y políticas de respuesta institucional.
- User Message: datos dinámicos correspondientes a cada consulta.

### Dificultad 2: formato de salida

Si bien la ejecución fue exitosa y Gemini respondió utilizando la documentación institucional, la respuesta no respetó la estructura JSON requerida.

### Solución planteada: incorporar un Structured Output Parser y ajustar la configuración del nodo Respond to Webhook.

#### 5. Incorporación del Structured Output Parser

Se accedió al nodo Basic LLM Chain y se habilitó la opción `Require Specific Output Format`.

Posteriormente, se agregó el subnodo "Structured Output Parser" , encargado de estructurar los datos de salida en formato JSON.

### Dificultad identificada: dentro de los parámetros de configuración se encontraron dos opciones para definir el esquema de salida:

1. Generate From JSON Example.
2. Define using JSON Schema.

Con el objetivo de determinar cuál de las dos opciones se adecuaba mejor a los requisitos del proyecto, se realizaron pruebas con ambas configuraciones.

#### 6. Primera configuración: Generate From JSON Example

Se seleccionó la opción `Generate From JSON Example` y se incorporó el siguiente ejemplo JSON:

```json
{
  "id": "consulta_001",
  "category": "institucion",
  "status": "resolved",
  "answer": "Puede contactar mediante correo electrónico.",
  "reason": null,
  "sources": ["institucion"]
}
```

Posteriormente, se realizaron dos pruebas desde la terminal.

#### Prueba 1: consulta que debía resolverse (resolved)

```powershell
irm http://localhost:5678/webhook-test/centro-horizonte -Method Post -ContentType "application/json" -Body '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
```

### Salida obtenida:

```text
id : consulta_001
categoría : institución
estado : resuelto
respuesta : La atención administrativa del Centro Horizonte se realiza exclusivamente a través del correo electrónico consultas@centrohorizonte.example. La organización no cuenta con una sede para atención presencial al público.
razón : nulo
fuentes
0 : institución
```

#### Prueba 2: consulta que debía derivarse a revisión humana (needs_review)

```powershell
irm http://localhost:5678/webhook-test/centro-horizonte -Method Post -ContentType "application/json" -Body '{"id":"consulta_002","question":"¿Habrá cursos presenciales en verano?"}'
```

**Salida obtenida:**

```text
id : consulta_002
categoría : Cursos
estado : resuelto
respuesta : La institución no publica información sobre cursos en modalidad presencial para el verano. Asimismo, según el calendario institucional, no existen horarios confirmados para actividades presenciales ni fechas de inicio anunciadas para enero de 2027.
razón : nulo
fuentes
0 : Cursos; Calendarios.
```

### Análisis de los resultados:

La primera consulta se resolvió, mientras que la segunda fue clasificada como resuelta, a pesar de que debía derivarse a revisión humana.

Durante el proceso de pruebas, también se identificaron dificultades con la opción `Generate From JSON Example` en situaciones correspondientes al estado `needs_review`, particularmente en relación con la estructura de los datos y el tratamiento de valores nulos.

Uso de inteligencia artificial: se solicitó a la IA una explicación sobre las diferencias entre las dos opciones de configuración y se utilizó como herramienta de apoyo para elaborar el ejemplo JSON.

#### 7. Segunda configuración: Define using JSON Schema

A partir del análisis anterior, se comprendió que, a diferencia de la opción `Generate From JSON Example`, que establece la estructura de salida mediante un ejemplo, la opción `Define using JSON Schema` permite definir explícitamente las reglas, los tipos de datos y los valores admitidos por el esquema, proporcionando mayor control sobre la estructura de la respuesta generada.

Se incorporó el siguiente esquema JSON sugerido:

```json
{
  "type": "object",
  "properties": {
    "id": {
      "type": "string"
    },
    "category": {
      "type": "string"
    },
    "status": {
      "type": "string"
    },
    "answer": {
      "type": ["string", "null"]
    },
    "reason": {
      "type": ["string", "null"]
    },
    "sources": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "id",
    "category",
    "status",
    "answer",
    "reason",
    "sources"
  ],
  "additionalProperties": false
}
```

### Pruebas realizadas:

Se ejecutaron nuevamente los dos comandos de prueba anteriores, manteniendo los mismos prompts y consultas, con el objetivo de comparar los resultados obtenidos mediante ambas configuraciones.

### Resultados obtenidos:

- La primera consulta se resolvió correctamente (`resolved`).
- La segunda consulta fue derivada a revisión humana (`needs_review`).
- Se respetaron los valores nulos y la estructura JSON solicitada.
- Se obtuvieron los seis campos obligatorios establecidos en el contrato de respuestas.

#### Conclusión: se optó por utilizar la configuración `Define using JSON Schema`, debido a que permite establecer explícitamente la estructura de salida y los tipos de datos requeridos por el proyecto.

### 8. Configuración y verificación del nodo Respond to Webhook

En esta etapa, se trabajó en la configuración de la comunicación entre n8n y Python, definiendo qué información debía devolver el workflow al procesador Python y asegurando que la respuesta respetara la estructura JSON establecida.

### Solución aplicada:

Se incorporó la siguiente expresión en el parámetro `Response Body`, arrastrándola desde el panel de entrada:

```text
{{ $json.output }}
```

Esta expresión permite recuperar únicamente la respuesta estructurada generada por Gemini, de manera que el nodo Respond to Webhook devuelva a Python los seis campos establecidos en el contrato de respuestas, sin incluir el objeto contenedor.

### Pruebas de verificación:

Se ejecutaron nuevamente los comandos utilizados en las pruebas anteriores.

Mediante estas pruebas, se comprobó que el workflow devuelve una estructura JSON acorde con el contrato de respuestas establecido en la Tarea 3.

Se verificó tanto el funcionamiento de una consulta resuelta como el de una consulta derivada a revisión humana, obteniendo respuestas coherentes con la política institucional y sin afirmaciones injustificadas aparentes.

### 9. Publicación del workflow

Se publicó el workflow en n8n y se configuró el archivo `config.json` con la URL de producción del Webhook, con el objetivo de establecer la comunicación entre Python y n8n.

### Resumen de las actividades realizadas:

- Construcción del workflow de gestión de consultas.
- Incorporación del modelo Gemini para el procesamiento de consultas.
- Diseño y reformulación del prompt.
- Identificación de dificultades y aplicación de soluciones.
- Comparación de las configuraciones del Structured Output Parser.
- Verificación de la estructura JSON mediante pruebas.
- Configuración del nodo Respond to Webhook.
- Publicación del workflow.
- Incorporación de la URL de producción en el archivo `config.json`.

#### Actividad pendiente: realizar la verificación final de la integración entre el procesador Python y el workflow de n8n.

## Wiston Travieso
### Fecha 06/12/2026 — Configuración del Entorno Local, Docker, Credenciales e Integración del Workflow (n8n) 
### Actividades realizadas:
- Configuración del Entorno de Desarrollo y Git
- Creación y activación del entorno virtual de Python
- Manejo del flujo de trabajo en Git: resolución de estados pendientes de merge, consolidación de la rama \`feature/wiston\` e integración directa en \`main\` (\`git add\`, \`git commit\` y \`git push origin main\`).
- Despliegue e Infraestructura Docker.
- Diagnóstico y solución del error de conexión con la API de Docker Desktop (inicio del servicio en Windows).
- Levantamiento del contenedor de mediante \`docker compose up -d --wait\` y verificación del estado \*healthy\* escuchando en \`http://localhost:5678\`.
- Comprobación del montaje de la base de conocimiento institucional en la ruta interna del contenedor \`/files/knowledge/knowledge\_base.md\`.
- Configuración y Solución de Credenciales de IA.
- Corrección del error de autenticación en n8n (cambio de proveedor de OpenRouter a la integración oficial de \*\*Google Gemini API\*\* con API Key individual de Google AI Studio).
- Repaso del Workflow de Consultas
- Problema: Trabajar en simultáno con n8n, Gabriela sube a git workflow.json y nosotros actualizamos los avances.
- Importación y prueba del archivo \`workflow.json\` colaborativo en n8n local.
- Solución al problema de lectura binaria de \`/files/knowledge/knowledge\_base.md\` en n8n mediante la extracción de texto (\`Extract from File\` o \`.binary.data.toText()\`) para alimentar el contexto de Gemini.
- Revisión detallada de las reglas de negocio, la política de respuesta (\`resolved\` vs \`needs\_review\`) y la validación estricta del contrato JSON (\`id\`, \`category\`, \`status\`, \`answer\`, \`reason\`, \`sources\`).

## Wiston Travieso
## 07/12/2026 — Prueba del procesador con n8n
Actividades realizadas:
1. Sincronizacion y Control de Versiones: Sincronizacion completa de cambios en la rama main mediante git pull y resolucion de estados de merge y configuraciones locales.
2. Ajustes y Correcciones Tecnicas para alinearse con el Webhook de n8n. Configuracion del Webhook: configuracion del nodo Webhook en metodo POST y respuesta sincrona mediante Respond to Webhook. Resolucion de error en Gemini API: solucion al error HTTP 404/500 cambiando el modelo a gemini-3.1-flash-lite.
3. Pruebas de Integracion y Persistencia: Ejecucion del lote inicial de 12 consultas desde inbox verificando el recorrido Python -&gt; n8n -&gt; Gemini -&gt; estado.json. Comprobacion de idempotencia: confirmacion de que las consultas finalizadas (resolved / needs\_review) son omitidas en ejecuciones posteriores y solo se reintentan aquellas en estado error. Comprobacion de incremento: procesamiento exitoso de una nueva consulta (consulta\_013.txt) sin alterar las consultas previas. Manejo defensivo de casos borde: deteccion local y registro de error para consultas vacias (consulta\_vacia.txt).
4. Documentacion Final: Elaboracion del informe de pruebas de integracion y persistencia en docs/pruebas.md. Actualizacion del archivo README.md con las instrucciones completas para levantar la infraestructura con Docker, configurar n8n y ejecutar el procesador Python.

Resultados: Sistema de gestion de consultas 100% operativo, probado de extremo a extremo, resistente a fallos e idempotente, con toda la documentacion tecnica al dia en el repositorio de GitHub.

## Juan cabrera
## 07/12/2026 — Prueba del procesador con n8n

Levanté n8n con Docker Compose e importé el workflow del equipo. Primero probé el webhook con `curl`. El procesador devolvía HTTP 404 porque `config.json` todavía apuntaba a `/webhook-test/`. Guardé la URL de producción (`/webhook/`) en mi configuración local y repetí la prueba.

`processor.py` guardó en `estado.json` 11 consultas en `resolved` y una en `needs_review`. La consulta vacía se registró como `error` sin enviarse. Volví a ejecutar el procesador y en n8n la última ejecución siguió siendo la #22. Eso confirmó que las 12 consultas finalizadas se omitieron.

**Pendiente del equipo.** Revisar en el workflow las consultas 009, 010 y 011. Sus respuestas tienen el formato esperado, pero deberían derivarse a revisión humana porque la base de conocimiento no permite responder todas las partes.


## 08/12/2026
- Participantes: Juan Cabrera, Gabriela RodrÃ­guez, Wiston Travieso

- Proposito de la sesión:
  + Crear pruebas.
  + Entre todos conversamos sobre el avance del proyecto, cumplimiento de las condiciones, verificación de las tareas, proyección de items faltantes.

- Creaciónn de los documentos: (inbox/pruebas) y actualización de bitacora de equipo (`docs/bitacora.md`).

- Próximos pasos y responsabilidades:
  + Definir nombre
  + Wiston: Documentar pruebas. Actualizar polí­ticas de estados.
  + Juan: Ajsutar script de Python para informar envi­o de respuestas luego de la ejecución. Y agregar en diseño.md descripción de módulo python.
  + Gabriela: Evaluar limitaciones, optimizar lectura de las bases de conocimiento en n8n para que cada preguntas no las vuelva a consultar.
  + Presentación.

## Wiston Travieso
## 10/12/2026 — Actualizar politica de estados

## Wiston Travieso
## 12/12/2026 — Documentar pruebas
Para cada caso: 
- La consulta o condición probada.
- El resultado esperado.
- El resultado obtenido.
- La conclusión y los problemas detectados


## 13/12/2026 — Visor de respuestas guardadas y Descripcion del modulo de python
- participante: Juan cabrera


Creé `respuestas.py` para ver en la terminal los resultados guardados en `estado.json`. Me basé en `processor.py` para abrir el archivo con `json.load()` y buscar cada registro por el identificador de la consulta.

Para cada consulta, usé `.get()` para buscar la respuesta en `answer`. Si el campo falta o está en `null`, muestro el motivo guardado en `reason`. Dejé las consultas en el mismo orden del archivo y agregué una línea entre ellas para que sea más fácil leerlas.

Hice el visor en un archivo aparte para poder consultar los resultados guardados sin volver a ejecutar el procesador. 

También agregué a docs/diseno.md una sección sobre processor.py. Expliqué cómo lee las consultas, las envía a n8n y guarda los resultados. Aclaré que el procesador verifica que el id devuelto sea el mismo que envió y que la categoría y el estado estén entre las opciones permitidas por el proyecto.
