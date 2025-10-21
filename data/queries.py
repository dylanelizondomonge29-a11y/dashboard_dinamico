import pandas as pd
from sqlalchemy import create_engine

# Cambia estos datos según tu MySQL
DB_USER = "dash_user"
DB_PASSWORD = "D@shUs3r2025!"
DB_HOST = "localhost"
DB_NAME = "dashboard_db"

# Crear engine de SQLAlchemy
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}")

def obtener_datos():
    query = "SELECT fecha, valor FROM tabla_ejemplo;"  # Ajusta con tu tabla real
    df = pd.read_sql(query, engine)
    return df
