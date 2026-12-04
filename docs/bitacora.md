# Bitácora del equipo

## Juan Cabrera:
### xxx
## Gabriela Rodríguez:
## 15:22 - 03/12/2026 - Preparación y verificación del entorno local: 
Se comenzó con la lectura de los archivos README.md, la guía de inicio y la especificación técnica del proyecto, con el objetivo de comprender los requisitos y preparar el entorno de trabajo.
Se extrajo el archivo ZIP correspondiente al starter. Para realizar este procedimiento, consulté a la inteligencia artificial sobre cómo extraer un archivo ZIP.
Luego, se inició el entorno Docker siguiendo las instrucciones de la guía de inicio, mediante los siguientes comandos:
---
docker compose up -d --wait
docker compose ps
---
Problema: inicialmente, al ejecutar Docker Compose desde una carpeta incorrecta, apareció el mensaje no configuration file provided: not found.
Solución: Se accedió a la carpeta que contenía el archivo compose.YAML y se ejecutó nuevamente los comandos.
Se accedió a n8n de manera local, se creó la cuenta de usuario y se configuró la credencial de Google Gemini mediante una clave API.
## Verificación de conexión con Gemini
Se creó un flujo de trabajo denominado workflow_centro_horizonte.json. Para comprobar el funcionamiento de la credencial, se utilizó un workflow básico compuesto por los siguientes nodos:
When Chat Message Receive -> Basic LLM Chain -> Google Gemini Chat Model (subnodo).
Se envió el siguiente mensaje desde el chat de n8n:
"Hola, responder únicamente si la conexión con Gemini funciona".
El modelo respondió correctamente, lo que permitió verificar el funcionamiento de la conexión con Gemini. 
## Verificación de la versión y documentación 
Se ejecutaron los siguientes comandos:
---
docker compose exec n8n n8n --version
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
---
La versión de n8n obtenida fue 2.46.5.
Se comprobó correctamente que el archivo knowledge_base.md se encuentra disponible dentro del contenedor de n8n. 
la ruta: /files/knowledge/knowledge_base.md
## 16:30 — Cierre.
Se detuvo el entorno local mediante el comando:
---
docker compose stop
---
Observación: solicité a mis compañeros sus correos electrónicos para agregarlos de colaboradores en n8n (no sé si se puede).
## 16:50 - 04/12/2026 - Continuación. 
Se inició el entorno Docker nuevamente, mediante los siguientes comandos:
---
docker compose up -d --wait
docker compose ps
---
Se accedió nuevamente a n8n localmente y, desde la sección Settings -> Users -> Invite, se agregaron los correos electrónicos de los integrantes del equipo.
Problema: No sé si funcionó y si tienen la posibilidad de editar el n8n.
Solución: Queda pendiente comprobar si las invitaciones permiten a los compañeros acceder y editar el workflow.
## Acceso al repositorio para verificar los avances
Se utilizó la terminal para clonar el repositorio de GitHub, acceder a las carpetas del proyecto y revisar el código desarrollado por un compañero.
Se utilizaron comandos como:
---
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
---
Se revisó el archivo processor.py para comprender su funcionamiento y determinar cómo se establecerá la comunicación entre Python y n8n.
## Verificación de Python y Docker compose
Se ejectuan los comandos:
---
python --version
docker compose version
---
Respuestas: 
Python 3.15.2 Habilitado. 
Docker Compose version v5.5.1 Habilitado.
## Pendiente: 
Integrar Python con n8n. (El enlace se debe subir config.JSON)

- Fecha 01/12/2026 Participantes: Juan Cabrera, Gabriela Rodríguez, Wiston Travieso

- Propósito de la sesión:
  + Crear un primer diseño que describa el recorrido de los datos, las responsabilidades de cada componente y posibles errores.
  + Organización de horarios de trabajo y roles.

- Creación de los documentos iniciales de arquitectura (`docs/diseno.md`) y bitácora de equipo (`docs/bitacora.md`).

- Próximos pasos y responsables:
  Todo el equipo: Revisar, documentación, organizar archivos y parametrizar contenedores.
