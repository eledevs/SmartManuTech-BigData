# --- IMPORTAMOS ---
import json # Convertir los datos en un formato que Kafka entienda
import time # Controlar el ritmo de envío
import random # simular los sensores de SmartManuTech
from datetime import datetime # fecha y hora a cada dato
from kafka import KafkaProducer # LlevaR los datos a Kafka

# --- CONFIGURACIÓN DE KAFKA ---
# dónde está Kafka?
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'], # donde corre Docker de Kafka
    # Esta línea convierte LOS datos en "paquetes" listos para viajar por la red
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    api_version=(0, 10, 1),
    request_timeout_ms=30000
)

def ejecutar_pipeline_real():
    print("--- Pipeline SmartManuTech: Enviando datos a Kafka ---")
    print("Presiona Ctrl+C para detener el flujo...\n")
    
    try:
        while True:
            # 1. CAPTURA DE DATOS 
            ahora = datetime.now().strftime("%H:%M:%S") # Cojo la hora actual
            temp = round(random.uniform(30, 110), 2)  # Simulo la temperatura entre 30 y 110 grados
            vib = round(random.uniform(0.5, 8.5), 2) # Invento una vibración entre 0 y 10
            luz = round(random.uniform(1.5, 5.0), 2) # Simulo el consumo de luz entre 1.5 y 5 kW
            
            # Creamos el mensaje 
            mensaje = {
                "timestamp": ahora,
                "temperatura": temp,
                "vibracion": vib,
                "consumo_kw": luz,
                "maquina_id": "LINEA_PROD_01"
            }
            
            # 2. DETECCIÓN DE ANOMALÍAS EN EL PIPELINE
            # El pipeline ya puede avisar de riesgos
            alerta_log = ""
            # alertamos
            if temp > 85 or vib > 7:
                alerta_log = " [RIESGO DETECTADO]"

            # 3. ENVÍO A LA TUBERÍA (KAFKA)
            # Enviamos el mensaje
            producer.send('datos_sensores', value=mensaje)
            
            # Mostramos en la terminal lo que estamos enviando
            print(f"[{ahora}] Enviado a Kafka -> Temp: {temp}°C | Vib: {vib} {alerta_log}")
            
            # Esperamos 2 segundos para no saturar el sistema
            time.sleep(2)
            
     # Pulsamos Ctrl+C para detener el programa
    except KeyboardInterrupt:
        print("\nPipeline detenido. Cerrando conexión con Kafka...")
        producer.close()

# Si se activa el script, arrancamos el sistema
if __name__ == "__main__":
    ejecutar_pipeline_real()