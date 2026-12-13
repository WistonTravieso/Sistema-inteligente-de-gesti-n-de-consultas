# Sistema de Gestión Automática de Consultas Institucionales

Las instituciones educativas reciben frecuentemente consultas relacionadas con cursos, inscripciones, horarios, certificaciones y otros aspectos administrativos. La gestión manual de estas consultas puede generar demoras y tareas repetitivas.

Como respuesta a esta problemática, desarrollamos un prototipo de sistema inteligente de gestión de consultas para el Centro Horizonte, una institución educativa ficticia.

El sistema integra Python, n8n y Google Gemini para automatizar el procesamiento, la clasificación y la respuesta de consultas utilizando una base de conocimientos institucional.

Cuando la información disponible no es suficiente para proporcionar una respuesta fundamentada, la consulta se deriva a revisión humana.

Además, el sistema permite validar y almacenar los resultados, gestionar errores y evitar el reprocesamiento de consultas previamente gestionadas.

Este proyecto fue desarrollado en equipo en el marco del Certificado en Desarrollo Digital con Inteligencia Artificial de UTEC.

## Objetivos

- Automatizar la gestión de consultas institucionales.
- Proporcionar respuestas fundamentadas en una base de conocimientos.
- Identificar consultas que requieren revisión humana.
- Garantizar que las respuestas cumplan con una estructura definida.
- Registrar los resultados y gestionar posibles errores.

## Tecnologías utilizadas

| Tecnología | Función dentro del proyecto |
|---|---|
| Python | Procesamiento, validación y almacenamiento de consultas. |
| n8n | Automatización y orquestación del flujo de trabajo. |
| Google Gemini | Análisis, clasificación y generación de respuestas mediante IA. |
| Docker | Ejecución de n8n en un entorno aislado. |
| Docker Compose | Configuración y gestión de la infraestructura. |
| JSON | Intercambio y almacenamiento de datos estructurados. |
| Markdown | Documentación y base de conocimientos institucional. |
| Git y GitHub | Control de versiones y trabajo colaborativo. |
---

## Arquitectura del sistema

El sistema está compuesto por tres componentes principales:

- **Procesador Python:** gestiona las consultas, establece la comunicación con n8n, valida las respuestas y almacena los resultados.
- **Workflow de n8n:** recibe las consultas, recupera la base de conocimientos y coordina la interacción con el modelo de inteligencia artificial.
- **Google Gemini:** analiza las consultas y genera respuestas utilizando la información institucional proporcionada.

### Flujo general de funcionamiento

```mermaid
flowchart TD
    A["Consultas en archivos .txt"] --> B["Procesador Python"]
    B --> C["Webhook de n8n - HTTP POST"]
    D["Base de conocimientos"] --> E["Google Gemini"]
    C --> E
    E --> F["Respuesta estructurada JSON"]
    F --> G["Validación en Python"]
    G --> H["Almacenamiento en estado.json"]
```

### Procesamiento de una consulta

1. Python lee los archivos de texto que contienen las consultas.
2. Verifica si cada consulta ya fue gestionada.
3. Envía las consultas pendientes a n8n mediante una solicitud HTTP POST.
4. n8n lee y extrae el contenido de la base de conocimientos institucional.
5. Google Gemini analiza la pregunta utilizando el contexto proporcionado.
6. Se genera una respuesta estructurada en formato JSON.
7. n8n devuelve la respuesta al procesador Python.
8. Python valida la estructura de la respuesta y almacena el resultado.

## Estructura del Proyecto

```text
├── docs/
│   ├── bitacora.md
│   ├── diseno.md
│   ├── especificacion_tecnica.md
│   └── pruebas.md
├── knowledge/
│   └── knowledge_base.md
├── procesador-consultas/
│   ├── inbox/
│   ├── config.example.json
│   ├── estado.json
│   ├── http_client.py
│   └── processor.py
├── workflow.json
├── docker-compose.yml
└── README.md
```
### Descripción de los componentes

| Archivo o directorio | Descripción |
|---|---|
| `docs/` | Documentación técnica y registro del desarrollo. |
| `knowledge/` | Información institucional utilizada para responder consultas. |
| `knowledge_base.md` | Base de conocimientos del Centro Horizonte. |
| `procesador-consultas/` | Módulo desarrollado en Python utilizando la biblioteca estándar. |
| `inbox/` | Directorio de consultas entrantes en archivos `.txt`. |
| `config.example.json` | Plantilla de configuración del procesador. |
| `estado.json` | Registro consolidado de estados y respuestas. |
| `http_client.py` | Módulo encargado de la comunicación HTTP con n8n. |
| `processor.py` | Lógica de lectura, procesamiento, validación y persistencia. |
| `workflow.json` | Exportación del flujo de trabajo de n8n. |
| `docker-compose.yml` | Configuración de la infraestructura local. |
| `README.md` | Presentación y guía de ejecución del proyecto. |

## Requisitos previos

Antes de ejecutar el proyecto, es necesario contar con:

- Python 3.11 o superior.
- Docker y Docker Compose.
- Una clave API de Google Gemini.
- Conexión a Internet para acceder al modelo de inteligencia artificial.
- Una copia local del repositorio.

## Instalación, configuración y ejecución

### 1. Iniciar la infraestructura

Desde la carpeta raíz del proyecto, ejecutar:

```bash
docker compose up -d
```

Verificar que el contenedor se encuentre en funcionamiento:

```bash
docker compose ps
```

### 2. Configurar el flujo de trabajo en n8n

1. Acceder desde el navegador a:

   http://localhost:5678

2. Importar el archivo `workflow.json`.
3. Configurar las credenciales de Google Gemini API.
4. Vincular las credenciales al nodo correspondiente.
5. Publicar o activar el flujo de trabajo.
6. Copiar la URL de producción del webhook.

### 3. Configurar el procesador Python

Ingresar a la carpeta del procesador:

```bash
cd procesador-consultas
```

Si todavía no existe el archivo `config.json`, crearlo a partir de la plantilla:

```bash
cp config.example.json config.json
```

En Windows PowerShell, también se puede utilizar:

```powershell
Copy-Item config.example.json config.json
```

Abrir el archivo `config.json` y colocar la URL de producción del webhook en el campo `webhook_url`.

Por ejemplo:

```json
{
  "webhook_url": "http://localhost:5678/webhook/centro-horizonte"
}
```

El ejemplo muestra únicamente el campo correspondiente al webhook. Se deben conservar los demás parámetros incluidos en la plantilla original.

Por seguridad, las credenciales y configuraciones privadas deben mantenerse fuera del repositorio.

### 4. Incorporar las consultas

Colocar las consultas dentro de la carpeta `inbox/`.

Cada consulta debe almacenarse en un archivo independiente con extensión `.txt`.

Por ejemplo:

```text
inbox/
├── consulta_001.txt
├── consulta_002.txt
└── consulta_003.txt
```

El contenido de `consulta_001.txt` podría ser:

```text
¿Cómo puedo contactar al área administrativa?
```

### 5. Ejecutar el procesador

Ejecutar el siguiente comando:

```bash
python3 processor.py
```

En Windows, dependiendo de la instalación de Python, también se puede utilizar:

```powershell
python processor.py
```

El procesador gestionará las consultas pendientes y almacenará los resultados.

## Resultados del procesamiento

Con la configuración de ejemplo, los resultados se almacenan en el archivo `estado.json`.

Cada consulta se identifica mediante el nombre de su archivo, sin la extensión `.txt`.

### Estados posibles

| Estado | Descripción |
|---|---|
| `resolved` | La consulta fue respondida utilizando la información disponible. |
| `needs_review` | La información disponible no permite resolver la consulta y se requiere revisión humana. |
| `error` | La consulta está vacía o se produjo un problema durante su procesamiento. |

El campo `reason` permite conocer el motivo de una derivación a revisión humana o de un error.

### Estructura de las respuestas de n8n

Las respuestas generadas por el workflow cumplen con un contrato JSON que contempla los siguientes campos:

| Campo | Descripción |
|---|---|
| `id` | Identificador de la consulta. |
| `category` | Categoría asignada a la consulta. |
| `status` | Estado de resolución. |
| `answer` | Respuesta generada. |
| `reason` | Justificación del resultado. |
| `sources` | Referencias a la información utilizada. |

El procesador Python valida que las respuestas cumplan con el contrato establecido antes de almacenarlas.

## Ejemplos de funcionamiento

Los siguientes ejemplos son ilustrativos y permiten comprender el comportamiento esperado del sistema.

### Caso 1: Consulta resuelta

**Consulta:**

¿Cómo puedo contactar al área administrativa?

**Resultado esperado:**

- Categoría: institución.
- Estado: `resolved`.
- Respuesta: información de contacto disponible en la base de conocimientos institucional.

### Caso 2: Consulta que requiere revisión humana

**Consulta:**

¿El Centro Horizonte ofrece cursos de cocina?

**Resultado esperado:**

- Categoría: cursos.
- Estado: `needs_review`.
- Motivo: la base de conocimientos no contiene información suficiente para responder la consulta.

### Caso 3: Consulta vacía

**Consulta:**

Archivo de texto sin contenido.

**Resultado esperado:**

- Estado: `error`.
- Motivo: la consulta está vacía.
- El archivo no se envía a n8n.

## Gestión de consultas previamente procesadas

El sistema utiliza el archivo `estado.json` para conservar el estado de las consultas entre diferentes ejecuciones.

Al ejecutar nuevamente el procesador:

- Las consultas en estado `resolved` se omiten.
- Las consultas en estado `needs_review` se omiten.
- Las consultas en estado `error` se vuelven a intentar.
- Las consultas vacías se registran sin enviarlas a n8n.

Este mecanismo permite evitar el reprocesamiento innecesario de consultas previamente gestionadas.

## Pruebas y documentación

Durante el desarrollo del proyecto se realizaron pruebas orientadas a verificar el funcionamiento de los componentes y su integración.

La documentación se encuentra disponible en los siguientes archivos:

- [Bitácora del proyecto](docs/bitacora.md): registro de actividades, dificultades y acuerdos del equipo.
- [Diseño del sistema](docs/diseno.md): diseño conceptual y arquitectura.
- [Especificación técnica](docs/especificacion_tecnica.md): contrato JSON y política de estados.
- [Registro de pruebas](docs/pruebas.md): documentación de las pruebas realizadas.

## Limitaciones del sistema

El proyecto constituye un prototipo funcional y presenta algunas limitaciones:

- Dependencia de la disponibilidad del servicio de Google Gemini.
- Necesidad de conexión a Internet.
- Dependencia de la calidad y actualización de la base de conocimientos.
- Posibilidad de que el modelo de inteligencia artificial genere respuestas imprecisas.
- Lectura y extracción repetitiva de la base de conocimientos ante cada consulta enviada a n8n.
- Necesidad de intervención humana cuando la información disponible resulta insuficiente.
- Interacción mediante archivos de texto y terminal, sin una interfaz gráfica.

## Posibles mejoras

Como parte de una futura evolución del sistema, se plantea:

- Optimizar la lectura de la base de conocimientos mediante mecanismos de almacenamiento y reutilización de su contenido.
- Detectar consultas con contenido idéntico para evitar procesamiento innecesario.
- Incorporar una interfaz gráfica para facilitar el ingreso y seguimiento de consultas.
- Implementar un sistema de gestión de consultas derivadas a revisión humana.
- Ampliar las pruebas de rendimiento, escalabilidad y confiabilidad.

## Equipo de desarrollo

- Gabriela Rodríguez
- Juan Cabrera
- Wiston Travieso
