## ✅SOLUCION PRUEBA TECNICA JUNIOR TRANSFORMACION DE DATOS

# Descripción
Este proyecto implementa el proceso completo de integración y consolidación de datos usando Python, siguiendo buenas prácticas de modularización, limpieza y transformación de información.

## Herramientas Utilizadas y librerias
- **Lenguaje**: Python 3.13
- **Librerías principales**:
Estas librerias estan declaradas en el **requirements.txt**
  - `pandas` - Procesamiento de datos y manipulacion con dataframes.
  - `openpyxl ` - Leer, escribir, modificar archivos de excel (.xlsx).
  - `pip install pandas==2.2.2 openpyxl==3.1.2`
  - `pip install -r requirements.txt`

### Instalación de python 
Tener Python 3.13 instalado. Verifica con:
```bash
python --version
```

### Enfoque
Se uso DataFrames de pandas para poder simular las tablas mediante consola y aplicar los diferentes joins mediante el metodo .merge(), donde se replico el comportamiento  de una base de datos relacional en memoria.

Tambien se tuvo que utilizar funciones de agrupacion tales como (GROUPY) Para calcular valores agregados como el metodo acumulado de pagos.

### Pasos para ejecutar y clonar 
1. git clone https://github.com/JuLian0705/Entrega-Prueba-Tecnica-intelibpo

2. python src/main.py

### Justificacion 
**calcular_datos.py**
Este archivo tiene una funcion definida con el siguiente nombre **calcular_campos**  esta funcion agrega columnas a el dataframe tales como FECHA_CORTE, FECHA_VENCIMIENTO(Si existe),DIAS_MORA_ACTUAL(0 o -1 si no hay fecha), ESTADO_OBLIGACION(Estado segun el monto acumulado)

**carga_de_archivo.py** 
Archivo que tiene la logica de la carga de archivos que provienen de 
la carpeta data donde estan los arvhivos xlsx y csv.

La funcion principla es cargue_de_archivos(ruta) esto lee los archivos necesarios del proyecto desde la ruta indicada. 

**cruze_de_tablas.py**
La funcion cruza las tablas mediante LEFT JOIN usando las columnas definidas como llave en cada archivo csv o xlsx, manteniendo todas las filas del dataframe principal ya gregando los datos coincidentes de los demas archivos.

**exportacion_de_Archivos.py**
Se define la función exportar_archivo_csv(consolidado), donde consolidado proviene del archivo cruzar_tablas.py. La función permite generar un archivo CSV con las columnas seleccionadas, que se mapean y parametrizan a partir de los LEFT JOIN realizados con los distintos archivos durante el cruce.

**limpiar_campos.py**
Este archivo tiene dos funcionalidades las cuales son las siguientes:
1. limpiar_columnas(dataframe) Este funcion  con el metodo strip remplazan todos los caracteres especiales que son internos por un guion bajo y con .str.upper convertimos los nombres de las columnas a mayusculas para homogeneizar

2. def normalizar_datos(archivo_asignacion, archivo_empresas, archivo_demograficos, archivo_rep_legal, archivo_zona_geo, archivo_pagos): esta funicon prepara y estandariza los datos los archivos antes de hacer los cruces, asegurando consistencias en los tipos de datos.

**main.py**
Este archivo importa todos los DataFrames y funciones definidas en los distintos scripts del proyecto y define la ruta donde se encuentran los archivos .xlsx y .csv.

### 🗣️ ANÁLISIS Y RETROSPECTIVA

1. 
 - `Lenguaje de programacion`: python
 - `Librerias principales`: Se utilizaron las librerías pandas para la manipulación y análisis de datos, datetime para el manejo de fechas y openpyxl para la lectura de archivos .xlsx y .csv.

Elegí Python, pandas, openpyxl y datetime porque permiten trabajar con DataFrames en memoria, lo cual es ideal para simular los cruces solicitados en la prueba mediante consola y generar un archivo CSV. Estas herramientas simulan operaciones de bases de datos relacionales de forma eficiente.

Los JOINs, agregaciones y transformaciones se realizan de manera vectorizada, lo que hace que el procesamiento de múltiples archivos sea rápido y reproducible.

2. ### ORDEN Y LOGICA DE CRUZES

 **LEFT JOIN DEMOGRAFICOS**
Se agrega primero la información clave de la tabla demograficos, como datos personales o identificativos.

Se hace un LEFT JOIN usando RUC de consolidado y NIT_OBLIGACION de demograficos para mantener todos los registros originales de asignacion, aunque no exista información en la tabla demográficos.
  **LEFT JOIN EMPRESA**
- Se renombra la columna RAZON_SOCIAL a OBLIGACION para homogenizar nombres y evitar       confusiones.
- Se guarda el número de registros antes del merge.
- Se realiza un LEFT JOIN entre consolidado y archivo_empresas usando RUC como clave, agregando la columna OBLIGACION al DataFrame principal.

  **LEFT JOIN REPRESENTANTE LEGAL**
- Se renombra RAZON_SOCIAL a RAZON_SOCIAL_REP_LEGAL.
- Se guarda el número de registros antes de unir la información.
- Se hace un LEFT JOIN usando RUC como clave para agregar la columna RAZON_SOCIAL_REP_LEGAL al DataFrame, asegurando que todos los registros de consolidado se mantengan.

  **LEFT JOIN REPRESENTANTE ZONA GEOGRAFICA**
- Se renombra RAZON_SOCIAL a RAZON_SOCIAL_ZONA para evitar conflictos con otras columnas.
- Se realiza un LEFT JOIN usando RUC como clave, agregando la información de zona geográfica al DataFrame.
- Se mantiene la totalidad de los registros de la tabla principal, aunque no exista información de zona para algunos RUC.

  **LEFT JOIN PAGOS**
- Se agrupan los pagos por RUC usando groupby y se suman los valores de TOTAL para obtener MONTO_PAGO_ACUMULADO.
- Se hace un LEFT JOIN con consolidado para agregar el monto de pagos acumulado a cada RUC.
- Se reemplazan los valores nulos (NaN) por 0 con .fillna(0) para indicar que la ausencia de pagos significa monto cero y evitar errores en cálculos posteriores.

### RETOS Y SOLUCIONES
- El mayor desafío técnico fue armar los cruces entre tablas, ya que la lógica era un poco compleja. Inicialmente no sabía que era necesario renombrar las columnas de los archivos CSV y XLSX para que coincidieran y no hubiera conflictos, lo cual resultó tedioso para implementar correctamente la lógica.
Otro reto fue la parte del estado de la obligación, ya que no estaba claro que era necesario cruzarlo con la razón social de la empresa para obtener la información correcta.

### APRENDIZAJE 
- Estructuraria el codigo con mejor logica ya que es muy largo y tedioso de entender pero mediante la separacion de archivos se puede entender de manera mas practica la logica.

Como desarrollador, reconozco que tengo margen para mejorar en la optimización de la lógica y en el manejo avanzado de Pandas, especialmente en aspectos más complejos que todavía no domino completamente como desarrollador junior.