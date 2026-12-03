from pathlib import Path
import json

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
    consulta = archivo.read_text(encoding="utf-8")# .read_text(...) lo lee y lo guarda en consulta
    if not consulta.strip():
        print(f"{identificador}:consulta vacía")
        estados[identificador] = {
                "status": "error",
                "reason": "la consulta esta vacía",
                }
        continue


    print(identificador)
    print(consulta)
with open(ruta_estado, "w", encoding="utf-8") as archivo_estado:
    json.dump(estados, archivo_estado, ensure_ascii=False, indent=2)
