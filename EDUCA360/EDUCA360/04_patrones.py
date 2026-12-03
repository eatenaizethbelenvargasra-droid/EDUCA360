# ==========================================
# EDUCA360
# CRITERIO 4: PATRONES Y TENDENCIAS
# ==========================================

import pandas as pd
import os

print("===== IDENTIFICACION DE PATRONES =====")

df = pd.read_csv("resultados/dataset_limpio.csv")

os.makedirs("resultados", exist_ok=True)

# 1. Abandono por carrera
print("\n1. ABANDONO POR CARRERA")

carrera = pd.crosstab(
    df["carrera"],
    df["abandono"],
    normalize="index"
) * 100

print(carrera.round(2))

# 2. Abandono por modalidad
print("\n2. ABANDONO POR MODALIDAD")

modalidad = pd.crosstab(
    df["modalidad"],
    df["abandono"],
    normalize="index"
) * 100

print(modalidad.round(2))

# 3. Abandono según trabajo
print("\n3. ABANDONO SEGUN TRABAJO")

trabajo = pd.crosstab(
    df["trabaja"],
    df["abandono"],
    normalize="index"
) * 100

print(trabajo.round(2))

# 4. Abandono según beca
print("\n4. ABANDONO SEGUN BECA")

beca = pd.crosstab(
    df["tiene_beca"],
    df["abandono"],
    normalize="index"
) * 100

print(beca.round(2))

# 5. Promedio y asistencia
print("\n5. PROMEDIO Y ASISTENCIA")

print(
    df.groupby("abandono")[
        ["promedio_general", "porcentaje_asistencia"]
    ].mean().round(2)
)

# 6. Materias reprobadas
print("\n6. MATERIAS REPROBADAS")

print(
    df.groupby("abandono")["materias_reprobadas"].mean()
)

# 7. Retrasos de pago
print("\n7. PAGOS RETRASADOS")

print(
    df.groupby("abandono")["pagos_retrasados"].mean()
)

# 8. Horas de trabajo
print("\n8. HORAS DE TRABAJO")

print(
    df.groupby("abandono")["horas_trabajo_semana"].mean()
)

# Guardar resultados
carrera.to_csv("resultados/patrones_carrera.csv")
modalidad.to_csv("resultados/patrones_modalidad.csv")
trabajo.to_csv("resultados/patrones_trabajo.csv")
beca.to_csv("resultados/patrones_beca.csv")

print("\nANALISIS DE PATRONES FINALIZADO")