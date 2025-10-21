# app.py
from dash import Dash, dcc, html, Input, Output
import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import plotly.express as px

# Configuración de Google Sheets
GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/17UPjlotodjvivaJx1uYBto334QQy2wy9pbAS3xo5Vm8/edit#gid=0"
JSON_KEYFILE = "config/credentials.json"

scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]

credentials = ServiceAccountCredentials.from_json_keyfile_name(JSON_KEYFILE, scope)
gc = gspread.authorize(credentials)

# Inicializar app
app = Dash(__name__)
app.title = "Dashboard Dinámico Google Sheets"

# Función para obtener datos
def obtener_datos():
    sh = gc.open_by_url(GOOGLE_SHEET_URL)
    worksheet = sh.sheet1
    data = worksheet.get_all_records()
    df = pd.DataFrame(data)
    return df

# Layout
app.layout = html.Div([
    html.H1("Dashboard Dinámico Google Sheets"),
    dcc.Dropdown(id="columna-seleccionada"),
    dcc.Graph(id="grafico-dinamico"),
    dcc.Interval(id="intervalo-actualizacion", interval=30*1000, n_intervals=0)
])

# Callback 1: Inicializa dropdown
@app.callback(
    Output("columna-seleccionada", "options"),
    Output("columna-seleccionada", "value"),
    Input("intervalo-actualizacion", "n_intervals")
)
def actualizar_dropdown(n):
    df = obtener_datos()
    columnas_numericas = [col for col in df.columns if col != "País"]
    opciones = [{"label": col, "value": col} for col in columnas_numericas]
    valor_inicial = columnas_numericas[0] if columnas_numericas else None
    return opciones, valor_inicial

# Callback 2: Actualiza gráfico
@app.callback(
    Output("grafico-dinamico", "figure"),
    Input("columna-seleccionada", "value"),
    Input("intervalo-actualizacion", "n_intervals")
)
def actualizar_grafico(columna_seleccionada, n):
    df = obtener_datos()

    # Validar que exista la columna seleccionada
    if columna_seleccionada not in df.columns:
        columnas_numericas = [col for col in df.columns if col != "País"]
        columna_seleccionada = columnas_numericas[0] if columnas_numericas else None

    # Validar que exista columna "País"
    if "País" not in df.columns:
        df["País"] = [f"País {i+1}" for i in range(len(df))]

    # Crear gráfico
    if columna_seleccionada:
        fig = px.bar(df, x="País", y=columna_seleccionada, title=f"Gráfico de {columna_seleccionada}")
    else:
        fig = px.bar(title="No hay datos disponibles")

    return fig

if __name__ == "__main__":
    app.run(debug=True)
