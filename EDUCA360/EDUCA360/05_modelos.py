# ==========================================
# EDUCA360
# CRITERIO 5: MACHINE LEARNING
# ==========================================

import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

print("===== ENTRENAMIENTO DE MODELOS =====")

df = pd.read_csv("resultados/dataset_limpio.csv")

# Variable objetivo
y = df["abandono"].map({
    "No": 0,
    "Sí": 1
})

# Variables predictoras
X = df.drop(columns=[
    "id_estudiante",
    "fecha_ingreso",
    "abandono"
])

# Identificar variables
numericas = X.select_dtypes(include="number").columns

categoricas = X.select_dtypes(
    exclude="number"
).columns

# Preparación de datos
preparacion = ColumnTransformer([
    ("numericas", Pipeline([
        ("imputacion", SimpleImputer(strategy="median")),
        ("escalado", StandardScaler())
    ]), numericas),

    ("categoricas", Pipeline([
        ("imputacion", SimpleImputer(strategy="most_frequent")),
        ("codificacion", OneHotEncoder(handle_unknown="ignore"))
    ]), categoricas)
])

# Separar entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Modelos
modelos = {
    "Regresion_Logistica": LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ),

    "Random_Forest": RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        class_weight="balanced"
    )
}

resultados = []

os.makedirs("resultados", exist_ok=True)

# Entrenamiento
for nombre, modelo in modelos.items():

    print("\n================================")
    print("MODELO:", nombre)
    print("================================")

    pipeline = Pipeline([
        ("preparacion", preparacion),
        ("modelo", modelo)
    ])

    pipeline.fit(X_train, y_train)

    predicciones = pipeline.predict(X_test)

    probabilidades = pipeline.predict_proba(X_test)[:, 1]

    exactitud = accuracy_score(y_test, predicciones)

    precision = precision_score(
        y_test, predicciones, zero_division=0
    )

    recall = recall_score(
        y_test, predicciones, zero_division=0
    )

    f1 = f1_score(
        y_test, predicciones, zero_division=0
    )

    auc = roc_auc_score(y_test, probabilidades)

    print("Exactitud:", round(exactitud, 4))
    print("Precisión:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1-score:", round(f1, 4))
    print("AUC-ROC:", round(auc, 4))

    print("\nMATRIZ DE CONFUSION")
    print(confusion_matrix(y_test, predicciones))

    print("\nREPORTE DE CLASIFICACION")
    print(classification_report(y_test, predicciones))

    resultados.append({
        "Modelo": nombre,
        "Exactitud": exactitud,
        "Precision": precision,
        "Recall": recall,
        "F1": f1,
        "AUC": auc
    })

    # Guardar modelo
    joblib.dump(
        pipeline,
        f"resultados/{nombre}.pkl"
    )

    # Guardar predicciones
    if nombre == "Random_Forest":

        predicciones_df = pd.DataFrame({
            "abandono_real": y_test.values,
            "abandono_predicho": predicciones,
            "probabilidad_abandono": probabilidades
        })

        predicciones_df.to_csv(
            "resultados/predicciones.csv",
            index=False
        )

# Comparar modelos
tabla = pd.DataFrame(resultados)

print("\n===== COMPARACION DE MODELOS =====")
print(tabla.to_string(index=False))

tabla.to_csv(
    "resultados/comparacion_modelos.csv",
    index=False
)

print("\nMODELOS ENTRENADOS Y GUARDADOS")