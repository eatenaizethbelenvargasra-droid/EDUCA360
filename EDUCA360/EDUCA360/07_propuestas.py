# ==========================================
# EDUCA360
# CRITERIO 7: PROPUESTAS
# ==========================================

import pandas as pd

print("===== SISTEMA DE ALERTAS EDUCA360 =====")

# Cargar predicciones
df = pd.read_csv("resultados/predicciones.csv")

# Clasificar riesgo
def clasificar_riesgo(probabilidad):

    if probabilidad < 0.30:
        return "Riesgo Bajo"

    elif probabilidad < 0.60:
        return "Riesgo Medio"

    else:
        return "Riesgo Alto"

df["nivel_riesgo"] = df[
    "probabilidad_abandono"
].apply(clasificar_riesgo)

# Proponer acciones
def recomendar(nivel):

    if nivel == "Riesgo Bajo":
        return "Seguimiento académico normal"

    elif nivel == "Riesgo Medio":
        return "Orientación y recomendaciones académicas"

    else:
        return "Tutorías y asesoramiento personalizado"

df["recomendacion"] = df["nivel_riesgo"].apply(recomendar)

# Mostrar resultados
print("\nDISTRIBUCION DE RIESGOS")

print(df["nivel_riesgo"].value_counts())

print("\nPRIMEROS ESTUDIANTES ANALIZADOS")

print(df.head(10).to_string(index=False))

# Guardar resultados
df.to_csv(
    "resultados/alertas_educa360.csv",
    index=False
)

print("\nSISTEMA DE ALERTAS GENERADO CORRECTAMENTE")