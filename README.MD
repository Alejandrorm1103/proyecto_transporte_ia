# Proyecto de Aprendizaje Supervisado aplicado al Transporte Masivo

## Descripción del proyecto
Este proyecto desarrolla un modelo de aprendizaje supervisado en Python para predecir el tiempo estimado de viaje en un sistema de transporte masivo. Para ello, se utilizó un dataset en formato CSV con variables como origen, destino, hora, día de la semana, clima, cantidad de pasajeros y transbordo.

## Objetivo
Construir un modelo predictivo capaz de estimar el tiempo de viaje a partir de variables operativas de un sistema de transporte masivo, utilizando técnicas de regresión supervisada.

## Herramientas utilizadas
- Python
- Visual Studio Code
- pandas
- scikit-learn
- matplotlib
- Git y GitHub

## Estructura del proyecto
- `data/transporte_masivo.csv`: dataset del proyecto
- `main.py`: código principal del modelo
- `README.md`: descripción general del proyecto
- `docs/`: archivos de apoyo para documentación
- `evidencias/`: espacio destinado a capturas y evidencias

## Metodología general
1. Creación del dataset en formato CSV.
2. Carga de datos con pandas.
3. Exploración básica del dataset.
4. Transformación de variables categóricas.
5. División de datos en entrenamiento y prueba.
6. Entrenamiento de un modelo de regresión lineal.
7. Evaluación mediante métricas de regresión.
8. Predicción de un nuevo caso simulado.

## Resultados
El modelo fue entrenado y evaluado con métricas como MAE, MSE, RMSE y R2. Además, se realizó una predicción de prueba para simular un caso real de uso en transporte masivo.

## Ejecución del proyecto
Para ejecutar el proyecto, usar el siguiente comando en la terminal:

```bash
python main.py