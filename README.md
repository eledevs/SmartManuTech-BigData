# 🏭 SmartManuTech: Big Data Pipeline 🚀

¡Bienvenida al repositorio del proyecto **SmartManuTech**! Este sistema monitoriza en tiempo real una línea de producción industrial utilizando una arquitectura de Big Data moderna y escalable.

## 🛠️ ¿Qué hace este proyecto?

El flujo de datos (Pipeline) sigue este camino de forma automática:

* **Generación**: Un script de Python simula sensores IoT de temperatura, vibración y luz.
* **Ingesta**: Los datos se envían en tiempo real a través de **Apache Kafka**.
* **Procesamiento**: Se analizan los datos al vuelo para detectar anomalías.
* **Almacenamiento**: Toda la información se guarda de forma persistente en una base de datos **MongoDB**.
* **Exposición**: Una API creada con **FastAPI** permite consultar el último estado de la máquina.
* **Visualización**: Un panel interactivo en **Grafana** muestra gráficas de las métricas críticas.

## 🏗️ Arquitectura del Sistema

Así es como se conectan todas las piezas de este proyecto:

```text
 [ Sensores Python ] 
          |
          v
 [   Apache Kafka    ] <--- (Ingesta en tiempo real)
          |
          v
 [ Python Consumer   ] ---> [ MongoDB (Base de Datos) ]
          |                           |
          v                           v
 [  Grafana Dash   ] <--- [  FastAPI (Exposición) ]
