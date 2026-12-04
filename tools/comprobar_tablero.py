"""Falla si los datos incrustados en el tablero no son los del JSON. Uso: python comprobar_tablero.py datos.json tablero.html"""
import json
import sys

datos = json.load(open(sys.argv[1], encoding="utf-8"))
html = open(sys.argv[2], encoding="utf-8").read()
if json.dumps(datos, ensure_ascii=False).replace("</", "<" + chr(92) + "/") not in html:
    sys.exit("RECHAZADO: el tablero no contiene los datos del JSON")
print("APROBADO: el tablero y el JSON coinciden")
