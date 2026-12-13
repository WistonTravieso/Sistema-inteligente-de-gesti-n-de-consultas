# Informe de Pruebas de Integración 
## 1. Resumen de la Integración
Se conectó el procesador Python con la URL de producción del workflow de n8n para realizar el recorrido completo de extremo a extremo: Archivo de consulta (.txt) ➔ Python ➔ Webhook n8n ➔ Google Gemini ➔ Python ➔ guardado en estado.json
## 2. Resultados de las Corridas 

### Corrida 1: Procesamiento Inicial (Lote Completo)
- Total de consultas en inbox: 12
- Resultados: Resueltas (\`resolved\`): 11 consultas. Derivadas (\`needs\_review\`): 0 consultas. Errores (\`error\`): 1 consulta.
- Observaciones:
  Todas las respuestas respetan el contrato JSON (\`id\`, \`category\`, \`status\`, \`answer\`, \`reason\`, \`sources\`).
  En cuanto al error, corresponde a la consulta 12 "reason": "El Webhook devolvió HTTP 500", revisando el Nodo de Gemini se comprueba This operation was aborted
"Original error: AbortError:"
Ese error (**AbortError** **/ "Esta operación fue abortada"**) en el nodo de **Google Gemini** ocurre cuando la solicitud al modelo de IA se interrumpió antes de recibir la respuesta.
¿Por qué sucede esto en n8n?

1. **Tiempo de espera agotado (** **Timeout** **):** Gemini tardó más tiempo del permitido en procesar el prompt junto con la base de conocimientos y la conexión de la cadena de n8n o LangChain canceló la petición.
2. **Límite de solicitudes por minuto (Rate Limit / Throttling):** Si se enviaron las 12 consultas muy rápido desde Python, Google AI Studio frena temporalmente las solicitudes en la cuenta gratuita, lo que provoca que la conexión quede en espera hasta abortarse.
3. **Interrupción manual o de red:** Una pequeña caída momentánea en la conexión entre Docker y la API de Google.
  
### Corrida 2: Verificación de Persistencia y Reintento 
- Segunda ejecución sin modificar la carpeta \`inbox/\`.
- Resultados: Resueltas (\`resolved\`): 11 consultas. Derivadas (\`needs\_review\`): 1 consulta. Errores (\`error\`): 0 consultas.
- Las consultas finalizadas (\`resolved\`) \*no generaron solicitudes a n8n\*\* y fueron omitidas correctamente.
- Las consultas en estado \`error\` fueron reintentadas.

### Corrida 3: Incorporación de Consulta Nueva
- Se agregó el archivo \`consulta\_013.txt\` al directorio \`inbox/\`.
- Resultados : El sistema procesó \*\*únicamente\*\* la nueva consulta \`consulta\_013\` e incorporó el resultado a \`estado.json\` sin alterar las anteriores.

- ## 3\. Problemas Detectados y Soluciones Aplicadas
- Deprecación de Modelo Gemini\*\*: Se seleccionó un modelo activo (\`gemini-3.1-flash-lite\`) en n8n para corregir errores HTTP 404.

# Informe de Evaluación, Pruebas y Mejora Continua
## 1\. Matriz de Pruebas y Evaluación Inicial (Línea de Base) 
### 1.1 Comprobaciones Técnicas y de Resiliencia
| Condición Probada | Resultado Esperado | Resultado Obtenido | Conclusión / Estado |
| :--- | :--- | :--- | :--- | 
| \*\*Consulta Vacía\*\* (\`consulta\_vacia.txt\`) | Detección local sin envío a n8n, registra \`status: error\`. | Detección inmediata en Python. Se asigna \`status: error\` y motivo explícito. | \*\*APROBADO\*\* | 
| \*\*Persistencia entre Ejecuciones\*\* | Omitir consultas en \`resolved\` y \`needs\_review\` en la 2da corrida. | No se enviaron peticiones a n8n para consultas finalizadas; se reintentaron errores. | \*\*APROBADO\*\* | 
| \*\*Respuesta JSON Inválida\*\* | Captura de violación de contrato en \`validar\_respuesta()\`. | Python detecta incoherencia de campos y asigna \`status: error\` técnico. | \*\*APROBADO\*\* | 
| \*\*Archivo de Estado Corrupto\*\* | Detención crítica sin sobreescribir ni borrar el archivo previo. | \`json.load\(archivo_estado)\` detecta \`JSONDecodeError\`, emitie alerta y aborta ejecución de forma segura. | \*\*APROBADO\*\* | 
| \*\*Fallo de Conexión con n8n\*\* | Captura de excepción de red (\`ConnectionError\`/Timeout). | Python registra \`status: error\` indicando falla en cliente HTTP. | \*\*APROBADO\*\* | --- 

### 1.2 Registro de Consultas (12 Starter + 3 Adicionales) 

