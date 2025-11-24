def exportar_archivo_csv(consolidado):
    columnas_finales = [
        'NUMERO_IDENTIFICACION','OBLIGACION','DIAS_MORA_ACTUAL',
        'MONTO_PAGO_ACUMULADO','ESTADO_OBLIGACION',
        'FECHA_CORTE','FECHA_VENCIMIENTO'
    ]
    
    consolidado = consolidado.rename(columns={'RUC': 'NUMERO_IDENTIFICACION'})

    for col in columnas_finales:
        if col not in consolidado.columns:
            consolidado[col] = None

    resultados = consolidado[columnas_finales]

    resultados.to_csv("sabana_final.csv", index=False)
    
    print("\nAuditoria de columnas vacias")
    print(consolidado.isna().sum())
    print("\nTabla Consolidada Final (primeras 20 filas):") 
    print(consolidado.head(20))
    print("Se ha generado correctamente el archivo: sabana_final.csv")
