import boto3

# Lista de archivos a subir
file_name = [
    "data_raw_products.csv",
    "data_raw_sales.csv"
]

def setup_local_s3():
    s3 = boto3.client(
        's3',
        endpoint_url='http://localhost:4566',
        aws_access_key_id='test',
        aws_secret_access_key='test',
        region_name='us-east-1'
    )
    
    bucket_name = "meli-inventory-data-lake"

    # Crear bucket si no existe
    try:
        s3.create_bucket(Bucket=bucket_name)
        print(f"Bucket '{bucket_name}' creado exitosamente.")
    except Exception as e:
        print(f"No se pudo crear el bucket: {e}")

    # Subir un archivo
    for i in file_name:
        s3.upload_file(
            f"data/{i}",
            bucket_name,
            f"landing/{i}"
        )
        print(f"Archivo {i} cargado en LocalStack S3.")

if __name__ == "__main__":
    setup_local_s3()