# ==========================================
# EDUCA360
# CRITERIO 3: ANALISIS EXPLORATORIO
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("===== ANALISIS EXPLORATORIO EDUCA360 =====")

df = pd.read_csv("resultados/dataset_limpio.csv")

os.makedirs("resultados/graficos", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Distribución del abandono
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="abandono")

plt.title("Distribución del abandono universitario")
plt.xlabel("Estado del estudiante")
plt.ylabel("Cantidad")

plt.savefig("resultados/graficos/01_abandono.png")
plt.close()

# 2. Abandono por carrera
plt.figure(figsize=(11, 6))

sns.countplot(
    data=df,
    x="carrera",
    hue="abandono"
)

plt.title("Abandono universitario por carrera")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("resultados/graficos/02_carreras.png")
plt.close()

# 3. Promedio académico
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="abandono",
    y="promedio_general"
)

plt.title("Promedio académico según abandono")

plt.savefig("resultados/graficos/03_promedios.png")
plt.close()

# 4. Porcentaje de asistencia
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="abandono",
    y="porcentaje_asistencia"
)

plt.title("Asistencia según abandono")

plt.savefig("resultados/graficos/04_asistencia.png")
plt.close()

# 5. Nivel de satisfacción
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="satisfaccion",
    hue="abandono"
)

plt.title("Satisfacción de los estudiantes")

plt.savefig("resultados/graficos/05_satisfaccion.png")
plt.close()

# 6. Mapa de correlaciones
numericas = df.select_dtypes(include="number")

plt.figure(figsize=(12, 8))

sns.heatmap(
    numericas.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlación entre variables")
plt.tight_layout()

plt.savefig("resultados/graficos/06_correlaciones.png")
plt.close()

# Resultados estadísticos
print("\nPROMEDIO ACADEMICO POR ABANDONO")

print(
    df.groupby("abandono")["promedio_general"].mean()
)

print("\nASISTENCIA POR ABANDONO")

print(
    df.groupby("abandono")["porcentaje_asistencia"].mean()
)

print("\nGRAFICOS GENERADOS CORRECTAMENTE")