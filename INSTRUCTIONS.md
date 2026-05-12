# Guía de Configuración y Despliegue
Este documento detalla todos los comandos necesarios para inicializar, configurar y ejecutar el pipeline de inventario.

## 1. Configuración del Entorno de Python
# Crear el entorno virtual
python -m venv venv

# Activar el entorno (Windows)
.\venv\Scripts\activate

# Actualizar pip
python -m pip install --upgrade pip

## 2. Instalación de Librerías Core
# Instalación del paquete en modo editable (usando pyproject.toml)
pip install -e .

# Instalación manual de dependencias clave
pip install dagster dagster-webserver dagster-dbt dbt-postgres
pip install fastapi uvicorn pandas sqlalchemy psycopg2-binary
pip install streamlit requests

## 3. Inicialización de Componentes
# Inicializar proyecto de Dagster (si se empieza de cero)
dagster project scaffold --name dagster_project

# Inicializar proyecto de dbt
dbt init dbt_meli

## 4. Comandos de Ejecución (Despliegue Local)
## A. Orquestación (Dagster)
# Iniciar la interfaz de Dagster y el demonio de ejecución
dagster dev

## B. Backend (FastAPI)
# Ejecutar la API con recarga automática
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload

## C. Frontend (Streamlit)
# Ejecutar el dashboard
streamlit run src.visualization.app.py

## D. Transformación Manual (dbt)
# Probar conexión a la base de datos
dbt debug

# Ejecutar modelos y tests
dbt build