# ==========================================
# PROYECTO EDUCA360
# CRITERIO 1: COMPRENSION DE LOS DATOS
# ==========================================

import pandas as pd

# 1. Cargar el dataset
df = pd.read_csv("dataset/dataset_abandono_universitario.csv")

# 2. Mostrar los primeros registros
print("\nPRIMEROS 5 REGISTROS")
print(df.head())

# 3. Mostrar cantidad de filas y columnas
print("\nDIMENSIONES DEL DATASET")
print("Filas:", df.shape[0])
print("Columnas:", df.shape[1])

# 4. Mostrar nombres de las columnas
print("\nNOMBRES DE LAS VARIABLES")
print(df.columns.tolist())

# 5. Mostrar tipos de datos
print("\nTIPOS DE DATOS")
print(df.dtypes)

# 6. Información general
print("\nINFORMACION GENERAL")
df.info()

# 7. Estadísticas descriptivas
print("\nESTADISTICAS DESCRIPTIVAS")
print(df.describe())

# 8. Variable objetivo
print("\nDISTRIBUCION DEL ABANDONO")
print(df["abandono"].value_counts())

# ==========================================
# ANALISIS DE VARIABLES CATEGORICAS
# ==========================================

print("\n===== DISTRIBUCION POR CIUDAD =====")
print(df["ciudad"].value_counts())

print("\n===== DISTRIBUCION POR CARRERA =====")
print(df["carrera"].value_counts())

print("\n===== DISTRIBUCION POR MODALIDAD =====")
print(df["modalidad"].value_counts())

print("\n===== ESTUDIANTES QUE TRABAJAN =====")
print(df["trabaja"].value_counts())

print("\n===== ESTUDIANTES CON BECA =====")
print(df["tiene_beca"].value_counts())

print("\n===== VALORES FALTANTES =====")
print(df.isnull().sum())

# ==========================================
# RESUMEN DE VARIABLES
# ==========================================

print("\n===== RESUMEN DE VARIABLES =====")

print("""
VARIABLES PERSONALES:
edad, genero, ciudad.

VARIABLES ACADEMICAS:
carrera, semestre, modalidad,
promedio_general, porcentaje_asistencia,
materias_inscritas, materias_reprobadas,
materias_retiradas, horas_estudio_semana.

VARIABLES ECONOMICAS:
trabaja, horas_trabajo_semana,
tiene_beca, pagos_retrasados,
deuda_mensual_bs.

VARIABLES ADICIONALES:
fecha_ingreso, acceso_internet,
satisfaccion.

VARIABLE OBJETIVO:
abandono.
""")

print("\n===== FIN DEL CRITERIO 1 =====")