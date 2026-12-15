

\# Optimización de la base de conocimientos



\## Descripción



Como parte de la evaluación de las limitaciones del sistema original, se desarrolló una solución alternativa experimental utilizando Data Tables de n8n.



El objetivo es evitar la lectura y extracción repetitiva del archivo `knowledge\_base.md` ante cada consulta, almacenando previamente su contenido para reutilizarlo.



Esta alternativa no modifica el funcionamiento del sistema principal.



\## Funcionamiento



La solución está compuesta por dos workflows:



\### 1. Carga de la base de conocimientos



Lee el archivo Markdown, extrae su contenido y lo almacena en una Data Table mediante la operación Upsert.



```mermaid

flowchart LR

&#x20;   A\[Manual Trigger] --> B\[Lectura del archivo]

&#x20;   B --> C\[Extracción del texto]

&#x20;   C --> D\[Data Table]

```



Se ejecuta inicialmente y cada vez que se modifica el documento institucional.



\### 2. Procesamiento optimizado de consultas



Recupera el conocimiento almacenado en la tabla y lo proporciona a Gemini para generar una respuesta.



```mermaid

flowchart LR

&#x20;   A\[Webhook POST] --> B\[Get row]

&#x20;   B --> C\[Basic LLM Chain]

&#x20;   D\[Gemini] -.-> C

&#x20;   E\[Structured Output Parser] -.-> C

&#x20;   C --> F\[Respond to Webhook]

```



\## Estructura



\- `workflow\_carga\_conocimiento.json`: carga y actualización del conocimiento.

\- `workflow\_consultas\_optimizado.json`: procesamiento alternativo de consultas.

\- `README.md`: documentación de la propuesta.



\## Instrucciones de configuración



1\. Iniciar n8n siguiendo las instrucciones del \[README principal](../README.md).

2\. Crear una Data Table llamada `centro\_horizonte\_knowledge`, con las columnas `Nombre` y `Contenido`, ambas de tipo String.

3\. Importar los dos workflows.

4\. Vincular la Data Table creada a los nodos correspondientes y configurar las credenciales de Gemini.

5\. Ejecutar manualmente el workflow de carga.

6\. Verificar que la tabla contenga el registro `knowledge\_base.md`.

7\. Ejecutar el workflow optimizado y enviar una consulta mediante el webhook de prueba:



```powershell

Invoke-RestMethod `

&#x20; -Uri "http://localhost:5678/webhook-test/centro-horizonte-optimizado" `

&#x20; -Method Post `

&#x20; -ContentType "application/json" `

&#x20; -Body '{"id":"consulta\_001","question":"Como puedo contactar al area administrativa?"}'

```



\## Comparación



| Operación | Original | Optimizado |

|---|---|---|

| Lectura y extracción del archivo | Por consulta | Durante la carga o actualización |

| Almacenamiento intermedio | No | Data Table |

| Nodos principales por consulta | 5 | 4 |

| Consulta a Gemini | Por consulta | Por consulta |



\## Pruebas preliminares



Se verificó:



\- La carga y actualización del conocimiento sin duplicar registros.

\- La resolución de una consulta sobre contacto administrativo.

\- La derivación a revisión humana de una consulta sobre cursos de cocina.



\## Ventajas y limitaciones



La alternativa elimina la lectura y extracción repetitiva del archivo y permite reutilizar su contenido.



Sin embargo, la tabla continúa consultándose por cada pregunta, Gemini sigue recibiendo el contenido completo y es necesario actualizar la tabla cuando cambia el documento original.



\## Conclusión



La propuesta constituye una alternativa funcional de optimización. Si bien se comprobó su funcionamiento mediante pruebas preliminares, queda pendiente una evaluación comparativa de rendimiento, consumo de tokens y escalabilidad.



Por este motivo, se presenta como una solución experimental independiente del sistema principal.



\---



\*\*Equipo:\*\* Gabriela Rodríguez, Juan Cabrera y Wiston Travieso.



