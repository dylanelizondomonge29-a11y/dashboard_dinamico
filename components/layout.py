from dash import html, dcc

def crear_layout(df):
    return html.Div([
        html.H1("Dashboard Dinámico Excel"),
        dcc.Dropdown(
            id="columna-seleccionada",
            options=[{"label": col, "value": col} for col in df.columns],
            value=df.columns[0]
        ),
        dcc.Graph(id="grafico-dinamico")
    ])
