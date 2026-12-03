# ==========================================
# EDUCA360
# CRITERIO 6: INTERPRETACION
# ==========================================

import pandas as pd

print("===== INTERPRETACION DE RESULTADOS =====")

df = pd.read_csv("resultados/dataset_limpio.csv")

modelos = pd.read_csv(
    "resultados/comparacion_modelos.csv"
)

# 1. Distribución del abandono
total = len(df)

abandonaron = (df["abandono"] == "Sí").sum()

continuan = (df["abandono"] == "No").sum()

porcentaje = abandonaron / total * 100

print("\nTOTAL DE ESTUDIANTES:", total)

print("ABANDONARON:", abandonaron)

print("CONTINUAN:", continuan)

print("PORCENTAJE DE ABANDONO:", round(porcentaje, 2), "%")

# 2. Comparación de modelos
print("\nCOMPARACION DE MODELOS")

print(modelos.to_string(index=False))

# 3. Mejor modelo según F1
mejor = modelos.loc[modelos["F1"].idxmax()]

print("\nMEJOR MODELO SEGUN F1-SCORE")

print(mejor["Modelo"])

print("F1-SCORE:", round(mejor["F1"], 4))

print("RECALL:", round(mejor["Recall"], 4))

print("AUC:", round(mejor["AUC"], 4))

# 4. Interpretación
print("\n===== CONCLUSION =====")

print(
    f"El dataset contiene {total} estudiantes. "
    f"Se identificaron {abandonaron} casos de abandono, "
    f"equivalentes al {porcentaje:.2f}%."
)

print(
    f"El modelo con mejor F1-score fue {mejor['Modelo']}."
)

print(
    "Los modelos permiten estudiar patrones y estimar "
    "el riesgo de abandono en los registros analizados."
)

print("\nINTERPRETACION FINALIZADA")