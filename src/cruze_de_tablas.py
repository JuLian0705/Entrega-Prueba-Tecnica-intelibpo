import pandas as pd
from datetime import datetime

def cruzar_tablas(archivo_asignacion, archivo_demograficos, archivo_empresas,
                   archivo_rep_legal, archivo_zona_geo, archivo_pagos):

    consolidado = archivo_asignacion.copy()
    print("Registros iniciales en Asignacion:", len(consolidado))
    # LEFT JOIN 1 - Demográficos
    if 'NIT_OBLIGACION' in archivo_demograficos.columns:
        registros_previos = len(consolidado)
        consolidado = consolidado.merge(
            archivo_demograficos, how='left', left_on='RUC', right_on='NIT_OBLIGACION'
        )
        print(f"Cruce Demograficos: {registros_previos} -> {len(consolidado)} registros")
    else:
        print("Demograficos no tiene columna NIT_OBLIGACION")
        
    # LEFT JOIN 2 - Empresas
    archivo_empresas = archivo_empresas.rename(columns={'RAZON_SOCIAL':'OBLIGACION'})
    registros_previos = len(consolidado)
    consolidado = consolidado.merge(archivo_empresas[['RUC','OBLIGACION']], how='left', on='RUC')
    print(f"Cruce Empresas: {registros_previos} -> {len(consolidado)} registros")

    # LEFT JOIN 3 - Representante Legal
    archivo_rep_legal_ren = archivo_rep_legal.rename(columns={'RAZON_SOCIAL':'RAZON_SOCIAL_REP_LEGAL'})
    registros_previos = len(consolidado)
    consolidado = consolidado.merge(archivo_rep_legal_ren, how='left', on='RUC')
    print(f"Cruce Rep Legal: {registros_previos} -> {len(consolidado)} registros")

    # LEFT JOIN 4 - Zona Geográfica
    archivo_zona_geo_ren = archivo_zona_geo.rename(columns={'RAZON_SOCIAL':'RAZON_SOCIAL_ZONA'})
    registros_previos = len(consolidado)
    consolidado = consolidado.merge(archivo_zona_geo_ren, how='left', on='RUC')
    print(f"Cruce Zona Geográfica: {registros_previos} -> {len(consolidado)} registros")

    # LEFT JOIN 5 - Pagos (Agregación)
    pagos_agregar = archivo_pagos.groupby('RUC', as_index=False)['TOTAL'].sum().rename(
        columns={'TOTAL':'MONTO_PAGO_ACUMULADO'}
    )
    registros_previos = len(consolidado)
    consolidado = consolidado.merge(pagos_agregar, how='left', on='RUC')
    consolidado['MONTO_PAGO_ACUMULADO'] = consolidado['MONTO_PAGO_ACUMULADO'].fillna(0)
    print(f"Cruce Pagos: {registros_previos} -> {len(consolidado)} registros")

    print("Todos los cruces se hicieron correctamente.")
    return consolidado
