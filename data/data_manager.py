import gspread
import pandas as pd
from oauth2client.service_account import ServiceAccountCredentials

def obtener_datos():
    # Ruta al archivo JSON de tu cuenta de servicio
    creds_path = "credentials.json"

    # Definir el alcance (scope) de Google Sheets
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]

    creds = ServiceAccountCredentials.from_json_keyfile_name(creds_path, scope)
    client = gspread.authorize(creds)

    # Abre tu Google Sheet usando la URL
    sheet = client.open_by_url("https://docs.google.com/spreadsheets/d/17UPjlotodjvivaJx1uYBto334QQy2wy9pbAS3xo5Vm8/edit#gid=0")
    worksheet = sheet.sheet1  # Primera hoja
    data = worksheet.get_all_records()  # Trae todos los datos como lista de diccionarios

    # Convertir a DataFrame
    df = pd.DataFrame(data)
    return df
