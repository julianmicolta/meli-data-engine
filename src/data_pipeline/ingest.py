import os
import boto3
import pandas as pd
from io import BytesIO
from sqlalchemy import create_engine, text

def run_ingestion():
    # 1. Configuración de conexión a la base de datos
    DB_URL = 'postgresql://admin:meli_password@localhost:5450/inventory_db'
    S3_ENDPOINT_URL = 'http://127.0.0.1:4566'
    BUCKET_NAME = 'meli-inventory-data-lake'

    engine = create_engine(DB_URL)

    # Cliente S3 para LocalStack
    s3_client = boto3.client(
        's3',
        endpoint_url=S3_ENDPOINT_URL,
        aws_access_key_id='test',
        aws_secret_access_key='test',
        region_name='us-east-1'
    )

    try:
        print("Conectando a LocalStack S3...")

        # 2. Lectura de archivos desde S3
        def read_s3_csv(key):
            obj = s3_client.get_object(Bucket=BUCKET_NAME, Key=key)
            return pd.read_csv(BytesIO(obj['Body'].read()))

        # 3. Transformación inicial
        df_products = read_s3_csv('landing/data_raw_products.csv')
        df_sales = read_s3_csv('landing/data_raw_sales.csv')

        # 3. Limpieza y transformación
        df_products = df_products.dropna(subset=['product_id'])
        df_sales = df_sales.dropna(subset=['order_id'])

        # 4. Preparación del esquema y carga
        with engine.connect() as conn:
            conn.execute(text("CREATE SCHEMA IF NOT EXISTS raw;"))
            conn.execute(text("DROP TABLE IF EXISTS raw.products CASCADE;"))
            conn.execute(text("DROP TABLE IF EXISTS raw.sales CASCADE;"))
            conn.commit()
        
        # Tabla: raw.products
        df_products.to_sql(
            name='products', 
            con=engine, 
            schema='raw', 
            if_exists='replace', 
            index=False
        )

        # Tabla: raw.sales
        df_sales.to_sql(
            name='sales', 
            con=engine, 
            schema='raw', 
            if_exists='replace', 
            index=False
        )

        print(f"Ingesta completada desde S3 a PostgreSQL. {len(df_products)} productos y {len(df_sales)} ventas en la BD.")
    
    except Exception as e:
        print(f"Error en la ingesta: {e}")
    
if __name__ == "__main__":
    run_ingestion()