# ==========================================
# PROYECTO EDUCA360
# CRITERIO 2: LIMPIEZA DE DATOS
# ==========================================

import pandas as pd
import numpy as np
import os

# Cargar datos originales
df = pd.read_csv(
    "dataset/dataset_abandono_universitario.csv"
)

print("===== LIMPIEZA DE DATOS EDUCA360 =====")

print("\nDIMENSIONES ORIGINALES")
print(df.shape)

# 1. Eliminar duplicados
print("\nDUPLICADOS EXACTOS:")
print(df.duplicated().sum())

df = df.drop_duplicates()

# Eliminar estudiantes repetidos por identificador
df = df.drop_duplicates(
    subset="id_estudiante",
    keep="first"
)

# 2. Corregir categorías
columnas = [
    "genero", "ciudad", "carrera",
    "modalidad", "trabaja",
    "tiene_beca", "acceso_internet"
]

for col in columnas:
    df[col] = df[col].str.strip()

df["ciudad"] = df["ciudad"].str.title()
df["modalidad"] = df["modalidad"].str.title()

for col in ["trabaja", "tiene_beca", "acceso_internet"]:
    df[col] = df[col].replace({
        "Si": "Sí",
        "SI": "Sí",
        "sí": "Sí",
        "no": "No",
        "NO": "No"
    })

# 3. Convertir variables numéricas
for col in [
    "promedio_general",
    "horas_estudio_semana",
    "deuda_mensual_bs"
]:
    df[col] = (
        df[col]
        .astype("string")
        .str.replace("Bs", "", regex=False)
        .str.replace("horas", "", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip()
    )

    df[col] = pd.to_numeric(
        df[col], errors="coerce"
    )

# 4. Corregir fechas
df["fecha_ingreso"] = pd.to_datetime(
    df["fecha_ingreso"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

df.loc[
    df["fecha_ingreso"] > "2025-12-31",
    "fecha_ingreso"
] = pd.NaT

# 5. Detectar valores imposibles

df.loc[~df["edad"].between(17, 80), "edad"] = np.nan

df.loc[
    ~df["promedio_general"].between(0, 100),
    "promedio_general"
] = np.nan

df.loc[
    ~df["porcentaje_asistencia"].between(0, 100),
    "porcentaje_asistencia"
] = np.nan

df.loc[
    ~df["satisfaccion"].between(1, 10),
    "satisfaccion"
] = np.nan

df.loc[
    ~df["horas_estudio_semana"].between(0, 80),
    "horas_estudio_semana"
] = np.nan

# 6. Rellenar valores numéricos faltantes
numericas = df.select_dtypes(
    include="number"
).columns

for col in numericas:
    df[col] = df[col].fillna(df[col].median())

# 7. Rellenar categorías faltantes
categoricas = [
    "genero", "ciudad", "carrera",
    "modalidad", "trabaja",
    "tiene_beca", "acceso_internet"
]

for col in categoricas:
    df[col] = df[col].fillna("Desconocido")

# Rellenar fechas faltantes
df["fecha_ingreso"] = df["fecha_ingreso"].fillna(
    df["fecha_ingreso"].mode()[0]
)

# 8. Crear carpeta de resultados
os.makedirs("resultados", exist_ok=True)

# 9. Guardar dataset limpio
df.to_csv(
    "resultados/dataset_limpio.csv",
    index=False,
    encoding="utf-8-sig"
)

# 10. Mostrar resultados
print("\n===== RESULTADOS FINALES =====")

print("Registros:", len(df))
print("Columnas:", len(df.columns))

print("Valores faltantes:",
      df.isnull().sum().sum())

print("Duplicados:",
      df.duplicated().sum())

print("\nDATASET LIMPIO GUARDADO CORRECTAMENTE")