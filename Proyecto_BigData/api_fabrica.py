from fastapi import FastAPI
from pymongo import MongoClient

app = FastAPI()
client = MongoClient('localhost', 27017)
db = client['SmartManuTech']
coleccion = db['historico_sensores']

@app.get("/estado")
def obtener_estado():
    # Buscamos el último dato guardado
    ultimo_dato = coleccion.find_one(sort=[("_id", -1)])
    
    if ultimo_dato:
        # --- LA SOLUCIÓN: Convertimos el ID de Mongo a texto ---
        ultimo_dato["_id"] = str(ultimo_dato["_id"])
        
        status = "ALERTA" if ultimo_dato['temperatura'] > 85 or ultimo_dato['vibracion'] > 7 else "OK"
        return {
            "maquina": ultimo_dato['maquina_id'], 
            "estado": status, 
            "lectura": ultimo_dato
        }
    return {"error": "No hay datos"}