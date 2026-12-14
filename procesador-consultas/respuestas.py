import json

with open("estado.json",encoding="utf-8") as archivo_respuestas:
    respuestas = json.load(archivo_respuestas)

for identificador in respuestas:
    registro = respuestas[identificador]
    texto = registro.get("answer")
    if texto is None:
        texto = registro.get("reason")
    print(identificador, texto)
    print("________________")
    
