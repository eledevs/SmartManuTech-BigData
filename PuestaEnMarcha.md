# Guía de Puesta en Marcha

Sigue estas instrucciones paso a paso para desplegar y ejecutar el ecosistema completo en tu entorno local.

---

## 1. Levantar la Infraestructura (Docker)

Primero, encendemos todos los servicios configurados en el archivo `docker-compose.yml` (Kafka, Zookeeper, MongoDB y Grafana):

```bash
docker-compose up -d
```

## 2. Lanzar el Flujo de Datos

Abre dos terminales adicionales y ejecuta los scripts para generar y almacenar los datos:

### Terminal A (Sensor IoT)
Genera los datos simulados.

```bash
python3.14 sensor_iot.py
```

### Terminal B (Almacenamiento)

Escucha Kafka y guarda en la base de datos.

```bash
python3.14 almacenamiento_db.py
```

## 3. Activar la API y Visualizar

Arranca el servidor de la API para exponer los resultados procesados:


### Terminal C: Iniciar el servidor FastAPI
```bash
python3.14 -m uvicorn api_fabrica:app --reload
```

* API: Abre http://127.0.0.1:8000/estado
 en tu navegador para ver el JSON con el análisis de riesgo.
* Grafana: Accede a http://localhost:3000
 (User/Pass: admin/admin) para monitorizar las métricas visualmente.
