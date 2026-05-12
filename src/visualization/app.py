import streamlit as st
import pandas as pd
import requests

# Configuración de la página
st.set_page_config(page_title= "Inventory Dashboard", page_icon ="📦", layout="wide")

# Título y breve descripción
st.title(f":material/inventory: Panel de Control de Inventario")

# Configuración de la URL de la API
API_URL = "http://127.0.0.1:8000/inventory/alerts"

@st.cache_data
def get_data():
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            return pd.DataFrame(response.json())
        else:
            st.error(f"Error al conectar: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Error: {e}")
        return None
    
# Lógica del Dashboard
data = get_data()

if data is not None:
    # Mostrar métricas
    st.metric("Total de Productos con Stock Bajo", len(data))
    
    # Mostrar la tabla de productos
    st.subheader("Tabla de Productos")
    st.dataframe(data, use_container_width=True)
    
    # Mostrar el gráfico de distribución de stock
    st.subheader("Distribución de Stock")
    chart_data = data.set_index("product_name")["current_stock"]
    st.bar_chart(chart_data, use_container_width=True)