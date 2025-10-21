from dash import dcc
import plotly.express as px

def generar_grafico(df, columna):
    fig = px.bar(df, x=df.index, y=columna, title=f"Gráfico de {columna}")
    return dcc.Graph(figure=fig)
