from carga_archivos import cargue_de_archivos
from limpiar_campos import limpiar_columnas, normalizar_datos
from cruze_de_tablas import cruzar_tablas
from calcular_datos import calcular_campos
from exportacion_de_Archivos import exportar_archivo_csv

ruta = "C:\\Users\\USER\\OneDrive\\Desktop\\Prueba-Tecnica-Intelibpo\\Data\\"#ruta donde estan los archivos

def main():
    archivo_asignacion, archivo_demograficos, archivo_empresas, archivo_rep_legal, archivo_zona_geo, archivo_pagos = cargue_de_archivos(ruta)
    for dataframe in [archivo_asignacion, archivo_demograficos, archivo_empresas, archivo_rep_legal, archivo_zona_geo, archivo_pagos]:
        limpiar_columnas(dataframe)

    normalizar_datos(archivo_asignacion, archivo_empresas, archivo_demograficos, archivo_rep_legal, archivo_zona_geo, archivo_pagos)

    consolidado = cruzar_tablas(archivo_asignacion, archivo_demograficos, archivo_empresas, archivo_rep_legal, archivo_zona_geo, archivo_pagos)
    
    consolidado = calcular_campos(consolidado)
    exportar_archivo_csv(consolidado)

if __name__ == "__main__":
    main()



