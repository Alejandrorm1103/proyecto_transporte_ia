import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Cargar el dataset
df = pd.read_csv("data/transporte_masivo.csv")

# Separar variables predictoras y variable objetivo
X = df.drop("tiempo_viaje", axis=1)
y = df["tiempo_viaje"]

# Transformar variables categóricas a formato numérico
X_transformado = pd.get_dummies(X, drop_first=False)

# Dividir los datos en entrenamiento y prueba
X_entrenamiento, X_prueba, y_entrenamiento, y_prueba = train_test_split(
    X_transformado, y, test_size=0.2, random_state=42
)

# Crear y entrenar el modelo de regresión lineal
modelo = LinearRegression()
modelo.fit(X_entrenamiento, y_entrenamiento)

# Realizar predicciones con los datos de prueba
predicciones = modelo.predict(X_prueba)

# Calcular métricas de evaluación
mae = mean_absolute_error(y_prueba, predicciones)
mse = mean_squared_error(y_prueba, predicciones)
rmse = mean_squared_error(y_prueba, predicciones) ** 0.5
r2 = r2_score(y_prueba, predicciones)

# Mostrar resultados de evaluación
print("=== MÉTRICAS DE EVALUACIÓN DEL MODELO ===")
print(f"MAE: {mae:.2f}")
print(f"MSE: {mse:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R2: {r2:.2f}")

# Crear un nuevo caso para simular una predicción
nuevo_viaje = pd.DataFrame([{
    "origen": "Norte",
    "destino": "Centro",
    "hora": 8,
    "dia_semana": "Lunes",
    "clima": "Lluvioso",
    "cantidad_pasajeros": 190,
    "transbordo": 1
}])

# Transformar el nuevo caso
nuevo_viaje_transformado = pd.get_dummies(nuevo_viaje)

# Alinear columnas con las usadas en el entrenamiento
nuevo_viaje_transformado = nuevo_viaje_transformado.reindex(
    columns=X_transformado.columns, fill_value=0
)

# Generar la predicción del nuevo viaje
prediccion_nueva = modelo.predict(nuevo_viaje_transformado)

# Mostrar la predicción final
print("\n=== PREDICCIÓN DE UN NUEVO VIAJE ===")
print(f"Tiempo estimado de viaje: {prediccion_nueva[0]:.2f} minutos")