from pathlib import Path
import json
from http_client import WebhookError, call_n8n
def validar_respuesta(respuesta, identificador):
    if not isinstance(respuesta, dict):
        raise ValueError("La respuesta debe ser un objeto JSON.")
    campos_obligatorios = {"id", "category", "status", "answer", "reason", "sources"}
    faltantes= campos_obligatorios.difference(respuesta)
    if faltantes:
        raise ValueError(f"faltan campos: {', '.join(sorted(faltantes))}")
    if respuesta["id"] != identificador:
        raise ValueError(f"El id de la respuesta debe ser {identificador!r}.")

    status = respuesta["status"]
    if status not in ("resolved", "needs_review"):
        raise ValueError (f"Status de respuesta invalido:{status!r}")
    categorias_validas = (
            "institucion",
            "cursos",
            "inscripciones",
            "horarios",
            "calendario",
            "certificaciones",
            "fuera_de_alcance",
            )
    categoria = respuesta["category"]
    if categoria not in categorias_validas:
        raise ValueError(f"categoria invalida: {categoria!r}")
    if status == "resolved":
        answer = respuesta["answer"]
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Una respuesta resolved debe tener texto en answer.")
        if respuesta["reason"] is not None:
            raise ValueError("Una respuesta resolved debe tener reason en null.")

    elif status == "needs_review":
        if respuesta["answer"] is not None:
            raise ValueError("Una respuesta needs_review debe tener answer en null.")
        reason = respuesta["reason"]
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("Una respuesta needs_review debe tener texto en reason.")
    sources = respuesta["sources"]
    if not isinstance(sources,list):
            raise ValueError("sources debe ser una lista.")
    fuentes_validas = ("institucion", "cursos", "inscripciones", "calendario", "certificaciones")
    for fuente in sources:
        if fuente not in fuentes_validas:
            raise ValueError(f"Fuente invalida: {fuente!r}")
    if len(sources) != len(set(sources)):
        raise ValueError("sources contiene fuentes repetidas.")
    if status == "resolved" and not sources:
        raise ValueError("Una respuesta resolved debe citar al menos una fuente.")



with open("config.json",encoding="utf-8") as archivo_config:
    config = json.load(archivo_config)

inbox = Path(config["inbox_dir"])
ruta_estado = Path(config["state_file"])
try:
    with open(ruta_estado, encoding="utf-8") as archivo_estado:
        estados = json.load(archivo_estado)
except FileNotFoundError:
    estados = {}
except json.JSONDecodeError as error:
    raise SystemExit(
            f"No se pudo leer estado.json. Revisa la linea {error.lineno} "
            f"y la columna {error.colno}."
            )
if not isinstance(estados, dict):
    raise SystemExit("estado.json debe contener un objeto JSON")
for identificador, registro in estados.items():
    if not isinstance(registro,dict):
        raise SystemExit(f"El registro de {identificador} debe ser un objeto JSON. ")
    status = registro.get("status")
    if status not in ("resolved", "needs_review", "error"):
        raise SystemExit(f"Estado inválido apra {identificador}:{status!r}")
for archivo in sorted(inbox.glob("*.txt")):
    identificador = archivo.stem #toma el nombre del archivo y le quita la extension (el .tx)
    estado_anterior = estados.get(identificador, {})
    if estado_anterior.get("status") in ("resolved", "needs_review"):
         continue

    consulta = archivo.read_text(encoding="utf-8").strip()

    if not consulta:
        print(f"{identificador}: consulta vacía")
        estados[identificador] = {
            "status": "error",
            "reason": "La consulta está vacía",
        }
        continue

    payload = {
        "id": identificador,
        "question": consulta,
    }
    try:
        respuesta = call_n8n(config["webhook_url"], payload)
        validar_respuesta(respuesta, identificador)
    except (WebhookError, ValueError) as error:
        estados[identificador] = {
                "id": identificador,
                "status": "error",
                "reason": str(error),
                }
    else:
        estados[identificador] = respuesta

with open(ruta_estado, "w", encoding="utf-8") as archivo_estado:
    json.dump(estados, archivo_estado, ensure_ascii=False, indent=2)


