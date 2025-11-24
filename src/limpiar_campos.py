def limpiar_columnas(dataframe):
    dataframe.columns = (
        dataframe.columns.str.strip()
                  .str.replace(r'\s+', '_', regex=True)
                  .str.replace(r'\n', '', regex=True)
                  .str.upper()
    )
    return dataframe

def normalizar_datos(archivo_asignacion, archivo_empresas, archivo_demograficos, archivo_rep_legal, archivo_zona_geo, archivo_pagos):
    for dataframe in [archivo_asignacion, archivo_empresas, archivo_demograficos, archivo_rep_legal, archivo_zona_geo, archivo_pagos]:
        if 'RUC' in dataframe.columns:
            dataframe['RUC'] = dataframe['RUC'].astype(str)

    if 'TERCERO' in archivo_demograficos.columns:
        archivo_demograficos['TERCERO'] = archivo_demograficos['TERCERO'].astype(str)

    archivo_pagos['TOTAL'] = (
        archivo_pagos['TOTAL'].astype(str)
                       .str.replace(',', '')
                       .astype(float)
                       .fillna(0)
    )
