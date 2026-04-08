from kafka import KafkaConsumer
from pymongo import MongoClient
import json

# 1. Conexión a la Base de Datos (MongoDB)
client = MongoClient('localhost', 27017)
db = client['SmartManuTech']
coleccion = db['historico_sensores']

# 2. Conexión a Kafka
consumer = KafkaConsumer(
    'datos_sensores',
    bootstrap_servers=['localhost:9092'],
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    api_version=(0, 10, 1)
)

print("--- SISTEMA DE ALMACENAMIENTO EN BASE DE DATOS ACTIVO ---")

try:
    for mensaje in consumer:
        dato = mensaje.value
        # GUARDAR EN MONGODB
        id_insertado = coleccion.insert_one(dato).inserted_id
        print(f"Guardado en MongoDB [ID: {id_insertado}]: {dato}")
except KeyboardInterrupt:
    print("Cerrando almacenamiento...")