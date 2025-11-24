from datetime import datetime
import pandas as pd

def calcular_campos(consolidado):
    consolidado['FECHA_CORTE'] = datetime.today()

    if 'FECHA_VENCIMIENTO' not in consolidado.columns:
        consolidado['FECHA_VENCIMIENTO'] = pd.NaT

    consolidado['FECHA_VENCIMIENTO'] = pd.to_datetime(
        consolidado['FECHA_VENCIMIENTO'], errors='coerce', dayfirst=True
    )

    consolidado['DIAS_MORA_ACTUAL'] = (
        consolidado['FECHA_CORTE'] - consolidado['FECHA_VENCIMIENTO']
    ).dt.days.fillna(-1).astype(int)

    def estado(row):
        if row['DIAS_MORA_ACTUAL'] == -1:
            return 'SIN FECHA'
        if row['MONTO_PAGO_ACUMULADO'] > 0 and row['DIAS_MORA_ACTUAL'] <= 30:
            return 'AL DIA'
        if row['MONTO_PAGO_ACUMULADO'] == 0 or row['DIAS_MORA_ACTUAL'] > 30:
            return 'EN MORA'
        return 'REVISION'

    consolidado['ESTADO_OBLIGACION'] = consolidado.apply(estado, axis=1)

    return consolidado
