# Sistema de Gestión Automática de Consultas Institucionales

Este proyecto es un prototipo integral de gestión de consultas educativas. El sistema combina un procesador en **Python**, un flujo de automatización orquestado en **n8n (Docker)** y un modelo de lenguaje con **Google Gemini** (`gemini-3.5-flash-lite`) para responder o derivar a revisión humana las consultas recibidas en archivos de texto.

---

## 📂 Estructura del Proyecto

```

├── docs/                       # Documentación del proyecto
│   ├── diseno.md               # Diseño conceptual y arquitectura
│   ├── bitacora.md             # Distribución de tareas y acuerdos del equipo
│   └── bitacora_ia.md          # Registro de uso y validación de la IA
├── knowledge/                  # Base de conocimiento institucional
│   └── knowledge_base.md       # Reglamento, cursos, inscripciones y horarios
├── inbox/                      # Consultas entrantes en archivos .txt
├── resultados/                 # Salida con persistencia acumulativa
│   └── resultados.json         # Registro consolidado de estados y respuestas
├── src/                        # Código fuente en Python (Biblioteca estándar)
│   ├── main.py                 # Punto de entrada y procesamiento batch
│   ├── processor.py           # Lógica de lectura, parseo y persistencia
│   └── http_client.py            # Módulo de transporte HTTP (call_n8n)
├── tests/                      # Suite de pruebas de comportamiento
├── workflow.json           # Exportación del flujo de trabajo en n8n
├── docker-compose.yml          # Infraestructura local de n8n v2.46.5
└── README.md                   # Guía de inicio y mapa del proyecto

```

---

## 👥 Equipo de Desarrollo

* **Gabriela Rodriguez**
* **Juan Cabrera**
* **Wiston Travieso** 
