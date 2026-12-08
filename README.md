# Sistema de Gestión Automática de Consultas Institucionales

Este proyecto es un prototipo integral de gestión de consultas educativas. El sistema combina un procesador en **Python**, un flujo de automatización orquestado en **n8n (Docker)** y un modelo de lenguaje con **Google Gemini** (`gemini-3.5-flash-lite`) para responder o derivar a revisión humana las consultas recibidas en archivos de texto.

---

## 📂 Estructura del Proyecto

```

├── docs/                         # Documentación del proyecto
│   ├── bitacora.md               # Distribución de tareas y acuerdos del equipo
│   ├── diseno.md                 # Diseño conceptual y arquitectura
│   ├── especificacion_tecnica.md # Contrato JSON y política de estados
│   ├── pruebas.md                # Registro de pruebas
├── knowledge/                    # Base de conocimiento institucional
│   └── knowledge_base.md         # Reglamento, cursos, inscripciones y horarios
├── procesador-consultas/         # Modulo en Python (Biblioteca estándar)
├── inbox/                        # Consultas entrantes en archivos .txt
│   ├── config.example.json       # Configuración local de ejemplo, sin claves
│   ├── estado.json               # Registro consolidado de estados y respuestas
│   ├── http_client.py            # Módulo de transporte HTTP (call_n8n)
│   └── processor.py              # Lógica de lectura, parseo y persistencia
├── workflow.json                 # Exportación del flujo de trabajo en n8n
├── docker-compose.yml            # Infraestructura local de n8n v2.46.5
└── README.md                     # Guía de inicio y mapa del proyecto

```
\## 🚀 Instrucciones para Conectar y Ejecutar el Sistema 

### 1\. Iniciar Infraestructura \`\`\`bash docker compose up -d

### 2\. Configurar e Importar Workflow

1. Ingressar a `http://localhost:5678`.
2. Importar `workflow.json` y vincular las credenciales de **Google Gemini API**.
3. Activar el workflow (**Active**).


### 3\ Ejecutar el procesador

1. Entrá a la carpeta `procesador-consultas`.

   ```bash
   cd procesador-consultas
   ```

2. Si todavía no tenés `config.json`, crealo a partir de la plantilla.

   ```bash
   cp config.example.json config.json
   ```

   Abrí `config.json` y poné la URL del webhook de tu equipo en `webhook_url`. El workflow de n8n tiene que estar activo. Guardá la URL real solo en tu copia local de `config.json`.

3. Poné las consultas en `inbox/`, una por archivo `.txt`, y ejecutá:

   ```bash
   python3 processor.py
   ```

### Dónde ver los resultados

Con la configuración de ejemplo, los resultados quedan en `estado.json`. Cada consulta se guarda con el nombre de su archivo sin `.txt`.

- `resolved` — La consulta tiene una respuesta.
- `needs_review` — La consulta requiere revisión humana. El campo `reason` explica el motivo.
- `error` — La consulta está vacía o hubo un problema al procesarla. El campo `reason` indica qué pasó.

Al ejecutar el programa otra vez, se saltean las consultas en `resolved` o `needs_review` y se vuelven a intentar las que quedaron en `error`. Las consultas vacías se registran sin enviarlas a n8n.

## 👥 Equipo de Desarrollo

* **Gabriela Rodriguez**
* **Juan Cabrera**
* **Wiston Travieso** 
