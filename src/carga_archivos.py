import pandas as pd

def cargue_de_archivos(ruta):
    archivo_asignacion = pd.read_excel(ruta + "Asignacion.xlsx", sheet_name="Asignacion", engine="openpyxl")
    archivo_demograficos = pd.read_excel(ruta + "Demograficos.xlsx", sheet_name="Demograficos", engine="openpyxl")
    archivo_empresas = pd.read_csv(ruta + "Empresas.csv", encoding='latin1', sep=';')
    archivo_rep_legal = pd.read_excel(ruta + "DATOS_ADICIONALES_REP_LEGAL_INTELIBPO.xlsx", sheet_name="DATOS_ADICIONALES_REP_LEGAL_INT", engine="openpyxl")
    archivo_zona_geo = pd.read_csv(ruta + "ZONA_GEOGRAFICA_Y_ACTIVIDAD_ECONOMICA.csv", encoding='latin1', sep=';')
    archivo_pagos = pd.read_excel(ruta + "PAGOS_AFPNET.xlsx", sheet_name="PAGOS_AFPNET", engine="openpyxl")

    return archivo_asignacion, archivo_demograficos, archivo_empresas, archivo_rep_legal, archivo_zona_geo, archivo_pagos