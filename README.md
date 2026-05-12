# Inventory Data Product Pipeline

Este proyecto implementa un pipeline de datos end-to-end para la gestión de inventarios, diseñado bajo una arquitectura de Data Lakehouse. El objetivo es procesar datos de stock, transformarlos mediante lógica de negocio y exponerlos a través de una API y un Dashboard de visualización.

## 1. Arquitectura del Proyecto
El flujo de datos sigue el siguiente camino:
1. **Ingesta:** Datos en formato CSV (simulando un Landing Zone en AWS S3) procesados con Python y Pandas.
2. **Orquestación:** Gestión del pipeline mediante **Dagster**, asegurando linaje y observabilidad.
3. **Transformación:** Modelado de datos en **PostgreSQL** utilizando **dbt** (Data Build Tool) para crear capas de Staging y Marts.
4. **Consumo:** - **FastAPI:** Capa de servicios para consulta de inventario crítico.
   - **Streamlit:** Dashboard interactivo para usuarios de negocio.

## 2. Stack Tecnológico
- **Lenguaje:** Python 3.12
- **Orquestador:** Dagster
- **Transformación:** dbt (Postgres adapter)
- **Base de Datos:** PostgreSQL 16 (Dockerized)
- **API:** FastAPI
- **Visualización:** Streamlit

## 3. Instalación y Uso

### Requisitos previos
- Docker & Docker Compose
- Python 3.12 (Virtualenv recomendado)

### Configuración del entorno
1. Clona el repositorio:
   ```bash
   git clone [https://github.com/tu-usuario/data-product-inventory-pipeline.git](https://github.com/tu-usuario/data-product-inventory-pipeline.git)
   cd data-product-inventory-pipeline