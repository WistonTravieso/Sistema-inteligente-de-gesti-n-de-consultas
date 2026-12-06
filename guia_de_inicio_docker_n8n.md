# Guía de inicio

Consulten la consigna y las tareas del proyecto en la plataforma. El contrato y los estados están en la [especificación técnica](especificacion_tecnica.md).

## Requisitos

- Docker iniciado, con Compose v2 o posterior, o Docker Desktop con Compose.
- Python 3.11 o posterior en el equipo local. Pueden comprobarlo con `python --version` en Windows o `python3 --version` en Linux, macOS o WSL.
- Acceso gratuito a Gemini API con una clave individual, disponible en [Google AI Studio](https://aistudio.google.com/apikey). Modelo previsto: `gemini-3.5-flash-lite`.

En Windows utilicen PowerShell. Los comandos de Docker de esta guía también funcionan en Linux, macOS y WSL.

## Iniciar n8n

Extraigan el starter y abran una terminal en la carpeta que contiene `compose.yaml`. Ejecuten:

```text
docker compose up -d --wait
docker compose ps
```

Abran [n8n local](http://localhost:5678), creen la cuenta local y agreguen una credencial de Google Gemini con su clave. La cuenta local de n8n y la cuenta de Google son distintas. Si necesitan ayuda con la credencial, consulten la [documentación oficial](https://docs.n8n.io/integrations/builtin/credentials/googleai/).

Comprueben que pueden acceder a n8n y que la credencial conecta correctamente. No guarden la clave en el código, el prompt, las capturas ni la configuración del procesador. Si el modelo previsto no está disponible en su capa gratuita, consulten al mentor.

## Verificar la versión y la documentación

La carpeta `knowledge/` se monta en modo de solo lectura dentro del contenedor. La base documental está en `/files/knowledge/knowledge_base.md`. Para verificar el entorno:

```text
docker compose exec n8n n8n --version
docker compose exec n8n ls -l /files/knowledge/knowledge_base.md
```

Al terminar deben tener n8n 2.46.5 accesible, la base documental montada y una credencial configurada. Registren en la bitácora las verificaciones y los problemas encontrados, sin incluir secretos. Continúen con las tareas de la plataforma para construir su solución.

## Detener y volver a iniciar

Para detener el entorno:

```text
docker compose stop
```

Para retomarlo, usen el mismo comando de inicio: `docker compose up -d --wait`. El volumen conserva la configuración, las credenciales y los workflows. No usen `docker compose down -v` para una detención habitual: elimina esos datos.

## Si n8n no inicia

Comprueben que Docker esté iniciado y consulten los mensajes con:

```text
docker compose logs --tail 100 n8n
```

Si el puerto 5678 está ocupado, consulten al mentor antes de modificarlo.



Paso a paso para **descargar, importar y probar el** **workflow.json** en tu n8n local:

---

### 📥 Paso 1: Obtener la versión más reciente en Git

En tu terminal, dentro de la carpeta del proyecto:

```
# 1. Traer los últimos cambios del repositorio
git pull origin main

```

*(Si estás trabajando en tu rama propia, puedes hacer* *git merge main* *o traer el archivo actualizado).*

---

### 📤 Paso 2: Importar `workflow.json` en tu n8n local

1. Asegúrate de que el contenedor de Docker esté activo (`docker compose up -d --wait`).
2. Abre tu navegador en **http://localhost:5678**.
3. En el panel principal de **Workflows**, haz clic en el botón de los tres puntos **...** (arriba a la derecha) y selecciona **Import from File** (o *Importar desde archivo*).
4. Selecciona el archivo **workflow.json** que acaba de bajarse en la raíz del proyecto.

---

### ⚙️ Paso 3: Ajustes Locales (Requisito Obligatorio)

Por motivos de seguridad, las credenciales de API jamás se incluyen dentro del `workflow.json`. Por lo tanto, debes vincular tu clave local:

1. **Vincular Credencial de Gemini:**
  * Abre el nodo de **Google Gemini** en el lienzo.
  * En la sección de credenciales, selecciona tu credencial de **Google Gemini API** previamente guardada.
2. **Verificar el Nodo de Lectura de Archivo:**
  * Confirma que el nodo de lectura apunte a la ruta interna `/files/knowledge/knowledge_base.md`.
3. **Verificar el Nodo Webhook:**
  * Confirma que el método HTTP esté en **POST** y que la respuesta esté configurada en *Using 'Respond to Webhook' Node*.

---

### 🧪 Paso 4: Probar y Activar el Workflow

1. **Probar la ejecución:**
  * Haz clic en el botón **Test Step** o **Listen for Test Event** en n8n.
  * Ejecuta tu script procesador de Python (`python processor.py`) o envía una petición de prueba para verificar que devuelva el contrato JSON correcto (`id`, `category`, `status`, `answer`, `reason`, `sources`).
2. **Activar en Producción:**
  * Una vez validado, cambia el interruptor del workflow en la esquina superior derecha de **Inactive** a **Active**.
  * A partir de ese momento, la URL de producción `/webhook/` estará lista para procesar todo el lote.