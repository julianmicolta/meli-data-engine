from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine
import pandas as pd

app = FastAPI(
    title="MELI Smart Inventory API",
    description="Servicio de alertas de inventario basado en la capa Marts de dbt",
    version="1.0.0"
)

# Conexión a PostgreSQL
DB_URL = 'postgresql://admin:meli_password@localhost:5450/inventory_db'
engine = create_engine(DB_URL)

@app.get("/inventory/alerts", tags=["Inventory"])
def get_inventory_alerts(status: str = None):
    """
    Retorna los productos con alertas de stock (CRITICAL, LOW STOCK).
    Permite filtrar por status opcionalmente.
    """

    try:
        query = "SELECT * FROM marts.fct_inventory_alerts"

        # Ejecutar la query
        df = pd.read_sql(query, engine)

        if df.empty:
            return {
                "message": "No hay alertas activas en este momento", 
                "data": []
            }
        
        return df.to_dict(orient='records')

    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail="Error interno del servidor de datos"
        )

@app.get("/health", tags=["System"])
def health_check():
    return {
        "status": "healthy", 
        "service": "meli-inventory-api"
    }