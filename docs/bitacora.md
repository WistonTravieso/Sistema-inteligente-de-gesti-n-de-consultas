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

Creé la función validar_respuesta() para comprobar que las respuestas de n8n cumplan con la estructura requerida antes de guardarlas. Utilicé isinstance() para verificar que la respuesta sea un diccionario, que las fuentes sean una lista y que las respuestas o motivos sean textos. Usé difference() para detectar si falta algún campo obligatorio y set() junto con len() para comprobar que no haya fuentes repetidas. Utilicé Path() para manejar las rutas de los archivos, glob() para encontrar únicamente los archivos .txt, read_text() para leer las preguntas y strip() para eliminar espacios y saltos de línea innecesarios de sus extremos. También utilicé get() para consultar si una pregunta ya fue resuelta o necesita revisión, evitando enviarla nuevamente a n8n. Puse try y except para los errores de comunicación o validación sin detener el procesamiento de las demás preguntas
Y ya luego use json.load()  y json.dump(). Que básicamente uno sirve para que el contenido de un .json python lo pueda leer y json.dump para guardar los datos en un .json.

**dificultades y correciones**: Al inicio, el aviso de consulta vacía aparecía con el identificador del archivo anterior. Movi "archivo.stem" al inicio del bucle para calcular el identificador antes de consultar el estado o registrar errores.

**pruebas**:Ejecuté el programa con estados de prueba y confirmé que omitía las consultas en `resolved` y `needs_review`. También probé el inbox vacío y un archivo de estado con una llave faltante. La revisión con un webhook simulado comprobó el guardado de respuestas completas, los errores técnicos y de validación, y el reintento en otra ejecución.

**Uso de IA.** Usé chatgpt como guía para escribir el código, interpretar errores de Python y preparar pruebas.

**Pendiente.** Configurar la URL del webhook del equipo, ejecutar una consulta real y comprobar en `estado.json` que se guarde la respuesta completa. Volver a ejecutar para confirmar que esa consulta se omite si quedó finalizada.

## Gabriela Rodríguez:

### 15:22 - 03/12/2026 - Preparación y verificación del entorno local:

Se comenzó con la lectura de los archivos README.md, la guía de inicio y la especificación técnica del proyecto, con el objetivo de comprender los requisitos y preparar el entorno de trabajo.

Se extrajo el archivo ZIP correspondiente al starter. Para realizar este procedimiento, consulté a la inteligencia artificial sobre cómo extraer un archivo ZIP.

Luego, se inició el entorno Docker siguiendo las instrucciones de la guía de inicio, mediante los siguientes comandos:

```
docker compose up -d --wait
docker compose ps
```

Problema: inicialmente, al ejecutar Docker Compose desde una carpeta incorrecta, apareció el mensaje no configuration file provided: not found.

Solución: Se accedió a la carpeta que contenía el archivo compose.YAML y se ejecutó nuevamente los comandos.

Se accedió a n8n de manera local, se creó la cuenta de usuario y se configuró la credencial de Google Gemini mediante una clave API.

#### Verificación de conexión con Gemini

Se creó un flujo de trabajo denominado workflow_centro_horizonte.json. Para comprobar el funcionamiento de la credencial, se utilizó un workflow básico compuesto por los siguientes nodos:

When Chat Message Receive -> Basic LLM Chain -> Google Gemini Chat Model (subnodo).

Se envió el siguiente mensaje desde el chat de n8n:

"Hola, responder únicamente si la conexión con Gemini funciona".

El modelo respondió correctamente, lo que permitió verificar el funcionamiento de la conexión con Gemini.

#### Verificación de la versión y documentación

Se ejecutaron los siguientes comandos:

```
docker compose exec n8n n8n --version
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
```

La versión de n8n obtenida fue 2.46.5.

Se comprobó correctamente que el archivo knowledge_base.md se encuentra disponible dentro del contenedor de n8n.

la ruta: /files/knowledge/knowledge_base.md

### Cierre 16:30
Se detuvo el entorno local mediante el comando:

```
docker compose stop
```

Observación: solicité a mis compañeros sus correos electrónicos para agregarlos de colaboradores en n8n (no sé si se puede).

### 16:50 - 04/12/2026 - Continuación.

Se inició el entorno Docker nuevamente, mediante los siguientes comandos:

```
docker compose up -d --wait
docker compose ps
```

Se accedió nuevamente a n8n localmente y, desde la sección Settings -> Users -> Invite, se agregaron los correos electrónicos de los integrantes del equipo.

Problema: No sé si funcionó y si tienen la posibilidad de editar el n8n.

Solución: Queda pendiente comprobar si las invitaciones permiten a los compañeros acceder y editar el workflow.

#### Acceso al repositorio para verificar los avances

Se utilizó la terminal para clonar el repositorio de GitHub, acceder a las carpetas del proyecto y revisar el código desarrollado por un compañero.

Se utilizaron comandos como:

```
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

Se revisó el archivo processor.py para comprender su funcionamiento y determinar cómo se establecerá la comunicación entre Python y n8n.

#### Verificación de Python y Docker compose

Se ejectuan los comandos:

```
python --version
docker compose version
```

Respuestas:

- Python 3.15.2 Habilitado.
- Docker Compose version v5.5.1 Habilitado.

#### Pendiente:

Integrar Python con n8n. (El enlace se debe subir config.JSON)
:
### 18:30 - 05/12/2026 – Construcción del workflow de consultas
Comencé a construir el siguiente flujo de trabajo en n8n:

Webhook -> Read/Write Files from Disk -> Extract from File

Configuración y observaciones:

1. Webhook: permite iniciar el flujo al recibir una solicitud HTTP.
2. Read/Write Files from Disk: permite leer y recuperar el archivo institucional del disco. Configuré el parámetro File(s) Selector con la ruta /files/knowledge/knowledge_base.md.
3. Extract from File: permite extraer el contenido del documento institucional para su posterior procesamiento.

### Dificultades encontradas:

1. Configuración del nodo Extract from File
Inicialmente seleccioné la operación Extract From JSON, porque interpreté que, como la consigna solicitaba devolver una respuesta en formato JSON, debía utilizar dicha operación.
Consulté a la IA y comprendí que estaba confundiendo el formato de entrada con el formato de salida. El documento institucional tiene extensión ".md" (Markdown), por lo que la operación adecuada es Extract From Text File. El formato JSON deberá generarse posteriormente a partir de la respuesta de Gemini.
2. Configuración del nodo Webhook
Inicialmente configuré el método HTTP como GET. Al intentar ejecutar el flujo, observé que permanecía esperando una solicitud HTTP.
Verifqué el archivo http.client.py que, según el README.md, es el encargado de establecer la comunicación entre Python y n8n mediante HTTP.
Al analizar el código, identifiqué que la función call_n8n() envía los datos en formato JSON mediante el método POST. Por lo tanto, mantener el Webhook configurado exclusivamente con GET generaría una incompatibilidad al conectar Python con n8n, impidiendo el inicio del flujo y la ejecución de los nodos posteriores.
Ejecute el comando:
```
Invoke-RestMethod http://localhost:5678/webhook-test/centro-horizonte Post
```
y verificó.

### Solución: Configurar el método HTTP del Webhook como POST.
## 17:30 - 06/12/2026 - Continuación:
El flujo actualmente: 
Webhook -> Read/Write Files from Disk -> Extrac from File -> Basic LLM Chain (Subnodo: Gemini) -> Respond to Webhook.
Usé el nodo Básic LLM Chain para definir el prompt que perocesará el modelo Gemini para estructurar la repsuesta.
Usé el nodo Respond Webhoook para personalizar las respuestas a las solicitudes entrantes ya que este trabaja en conjunto con Webhook.
Luego diseñé un primer prompt para el Basic LLM Chain: 

"Responde la consulta utilizando exclusivamente la información del siguiente documento institucional.

Documento institucional:
{{ $json.data }}

Identificador de consulta:
{{ $('Webhook').item.json.body.id }}

Pregunta:
{{ $('Webhook').item.json.body.question }}

Si no encuentras información suficiente en el documento, indícalo. No inventes información".
Los comandos seleccionados los arrastre desde el input (entrada) hasta el prompt.
{{ $json.data }}: Encargado de recuperar la información institucional.
{{ $('Webhook').item.json.body.id }}: Recupera el identificador de la consulta.
{{ $('Webhook').item.json.body.question }}: Recupera la pregunta que debe procesar el gemini.

Prueba: Inicié el Listen for test event en el nodo Webhook.
Luego ejecuté este comando: 

```
irm http://localhost:5678/webhook-test/centro-horizonte -Method Post -ContentType "application/json" -Body '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
```
Observación: Consulté a la IA sobre la estructura del comando irm en la terminal para realizar pruebas del workflow de n8n. Esto me permitió comprender cómo enviar una solicitud HTTP mediante el método POST, incorporando el identificador y la pregunta en formato JSON.
La ejecución funcionó correctamente desde el punto de vista técnico, pero no cumplio con el contrato de respuestas. 

Apartir de la primera prueba del workflow, identifiqué dos aspectos que necesitaban ajustes:
1. El primero estaba relacionado con el contenido del prompt, ya que era necesario incorporar las políticas de respuesta institucional establecidas en la consigna. 
Para solucionarlo, reformulé el prompt con IA y separé las instrucciones permanentes (System Message) de los datos dinámicos (User Message).
2. El segundo estaba relacionado con el formato de salida. Si bien la ejecución fue exitosa y Gemini respondió utilizando la documentación institucional, la respuesta no respetó la estructura JSON requerida. 
Para solucionar este problema, se plantea incorporar un Structured Output Parser y ajustar la configuración del nodo Respond to Webhook.
Entonces ingresé al Basic LLM Chain, y coloque la opción Requiere un formato de salida específico. 
Agregué el subnodo Structured Output Parser que está encargado de devolver los datos en formato JSON.
### Dificultad que encontré: 
En parámetros aparecía tipos de esquemas, entre ellos dos opciones: 
1. Generate From JSON Example
2. Define using JSON Schema
### Pruebas:
#### Para el primer parámetro: 
En el ejemplo JSON coloqué: 
{
  "id": "consulta_001",
  "category": "institucion",
  "status": "resolved",
  "answer": "Puede contactar mediante correo electrónico.",
  "reason": null,
  "sources": ["institucion"]
}
Luego, ejecuté en la terminal los siguientes comandos de prueba: 
#### Consulta derivada Resolved:
```
irm http://localhost:5678/webhook-test/centro-horizonte -Method Post -ContentType "application/json" -Body '{"id":"consulta_001","question":"¿Cómo puedo contactar al área administrativa?"}'
```
#### Salida: 
id : consulta_001
categoría : institución
estado : resuelto
respuesta : La atención administrativa del Centro Horizonte se realiza exclusivamente a través del correo electrónico consultas@centrohorizonte.example. La organización no cuenta con una sede para atención presencial al público.
razón : nulo
fuentes
0 : institución
#### Consulta derivada a needs_review:
```
irm http://localhost:5678/webhook-test/centro-horizonte -Method Post -ContentType "application/json" -Body '{"id":"consulta_002","question":"¿Habrá cursos presenciales en verano?"}'
```
#### Salida:
id : consulta_002
categoría : Cursos
estado : resuelto
respuesta : La institución no publica información sobre cursos en modalidad presencial para el verano. Asimismo, según el calendario institucional, no existen horarios confirmados para actividades presenciales ni fechas de inicio anunciadas para enero de 2027.
razón : nulo
fuentes
0 : Cursos; Calendarios.  
#### Conclusión:
El parámetro Generate From JSON Example genera un expeción en situaciones derivadas a needs_review, por lo que tiende a lanza un error.
Uso de IA: Le solicité que me explicara la difrencia entre los parámetros, y la utilicé como guía para escribir el ejemplo JSON.
#### Para el segundo parámetros: 
Comprendí que, a diferencia de la opción Generate From JSON Example, que permite establecer la estructura de salida mediante un ejemplo, Define using JSON Schema permite definir explícitamente las reglas, los tipos de datos y los valores permitidos, proporcionando mayor control sobre la respuesta generada
El ejemplo Json sugerido:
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
Realicé nuevamente las dos pruebas anteriores, manteniendo los mismos prompts y consultas. En esta ocasión, ambas respuestas fueron satisfactorias. La primera consulta se resolvió correctamente y la segunda fue derivada a revisión humana, respetando los valores nulos y la estructura solicitada. 
El código anterior cumple con los seis requisitos básicos del contrato de respuestas. 
### Cierre - 2:30 - 07/12/2026
Verificación del Respond to Webhook.
En esta etapa, se debe configurar la comunicación entre n8n y Python, definiendo qué información debe devolver el workflow al procesador Python y asegurando que la respuesta respete la estructua JSON.
#### Solución: 
Arrastré al parámetro Response Body el comando {{ $json.output }} permite extraer únicamente la respuesta generada por Gemini, para que el nodo Respond to Webhook devuelva a Python los seis campos establecidos en el contrato, sin incluir el objeto contenedor.
#### Pruebas:
Se volvió a ejecutar los comandos anteriores. Mediante las pruebas realizadas, se comprobó que el workflow devuelve un JSON que respeta el contrato de respuesta establecido en la Tarea 3. Se verificó tanto el funcionamiento de una consulta resuelta como el de una consulta derivada a revisión humana, obteniendo respuestas coherentes con la política institucional y sin afirmaciones injustificadas aparentes.
#### Observación: 
Publiqué el workflow y configuré el archivo config.json con la URL de producción para establecer la comunicación entre Python y n8n.
Pendiente: Verificación final de la integración con Python.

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
  + Entre todos conversamos sobre el avance del proyecto, cumplimiento de las condiciones, verificaciÃ³n de las tareas, proyecciÃ³n de items faltantes.

- Creaciónn de los documentos: (inbox/pruebas) y actualización de bitacora de equipo (`docs/bitacora.md`).

- Próximos pasos y responsabilidades:
  + Definir nombre
  + Wiston: Documentar pruebas. Actualizar polí­ticas de estados.
  + Juan: Ajsutar script de Python para informar envÃ­o de respuestas luego de la ejecución. Y agregar en diseño.md descripción de módulo python.
  + Gabriela: Evaluar limitaciones, optimizar lectura de las bases de conocimiento en n8n para que cada preguntas no las vuelva a consultar.
  + Presentación.
