# Proyecto de Aprendizaje Supervisado aplicado a un Sistema de Transporte Masivo

## Portada
**Título:** Proyecto de Aprendizaje Supervisado aplicado a un Sistema de Transporte Masivo  
**Asignatura:** Inteligencia Artificial  
**Estudiante:** [Escribe aquí tu nombre]  
**Docente:** [Escribe aquí el nombre del docente]  
**Fecha:** [Escribe aquí la fecha de entrega]  

## Introducción
El presente proyecto académico desarrolla un modelo de aprendizaje supervisado orientado a la predicción del tiempo estimado de viaje en un sistema de transporte masivo. Para ello, se diseñó un conjunto de datos en formato CSV con variables relacionadas con el origen, destino, hora, día de la semana, clima, cantidad de pasajeros y transbordo. Posteriormente, se implementó un modelo de regresión lineal en Python, utilizando herramientas de análisis de datos y aprendizaje automático.

## Objetivos

### Objetivo general
Desarrollar un modelo de aprendizaje supervisado en Python que permita predecir el tiempo estimado de viaje en un sistema de transporte masivo.

### Objetivos específicos
- Construir un dataset en formato CSV con variables relevantes del problema.
- Preparar y transformar los datos para su uso en un modelo supervisado.
- Entrenar un modelo de regresión lineal con scikit-learn.
- Evaluar el desempeño del modelo mediante métricas de regresión.
- Documentar el proceso técnico y académico del desarrollo.

## Descripción del problema
En los sistemas de transporte masivo, el tiempo de viaje puede variar según múltiples factores operativos y contextuales, tales como la hora del día, la cantidad de pasajeros, la existencia de transbordos y las condiciones climáticas. En este contexto, se plantea la necesidad de estimar el tiempo de recorrido a partir de dichas variables, utilizando un enfoque de aprendizaje supervisado de tipo regresión.

## Descripción del dataset
El dataset fue elaborado en formato CSV para simular el comportamiento de un sistema de transporte masivo. Se compone de 20 registros y 8 variables.

Las variables utilizadas fueron:
- **origen:** punto de salida del trayecto.
- **destino:** punto de llegada del trayecto.
- **hora:** hora del día en la que se realiza el viaje.
- **dia_semana:** día en que ocurre el desplazamiento.
- **clima:** condición climática del momento.
- **cantidad_pasajeros:** número estimado de usuarios en el sistema.
- **transbordo:** indica si hubo cambio de ruta o conexión.
- **tiempo_viaje:** variable objetivo expresada en minutos.

## Metodología
La metodología del proyecto se desarrolló de manera secuencial. Primero se creó el dataset y se almacenó en formato CSV. Luego se cargó el archivo en Python mediante la librería pandas. Después se realizó una revisión estructural del conjunto de datos y se verificó la ausencia de valores nulos. Posteriormente, se separaron las variables predictoras y la variable objetivo. Las variables categóricas fueron transformadas a formato numérico mediante codificación binaria. A continuación, los datos se dividieron en entrenamiento y prueba. Finalmente, se entrenó un modelo de regresión lineal, se realizaron predicciones y se evaluó el desempeño con métricas cuantitativas.

## Desarrollo en Python
El desarrollo se realizó en Visual Studio Code utilizando Python y librerías como pandas, scikit-learn y matplotlib. El archivo principal `main.py` contiene la lógica de carga de datos, transformación de variables, división del dataset, entrenamiento del modelo, evaluación y generación de una predicción simulada.

## Pruebas realizadas
Durante el desarrollo se efectuaron pruebas parciales para validar cada etapa del proyecto, incluyendo la carga del dataset, la inspección de columnas, la revisión de valores nulos, la transformación de variables categóricas, la separación de datos en entrenamiento y prueba, y la ejecución del modelo con datos de prueba. Posteriormente, todas estas etapas fueron integradas en una versión final del archivo principal.

## Resultados obtenidos
El modelo fue capaz de generar predicciones sobre el tiempo estimado de viaje a partir de las variables de entrada definidas. Su desempeño fue evaluado mediante MAE, MSE, RMSE y R2. Además, se realizó una predicción de un nuevo caso simulado para representar un posible uso práctico del sistema en un contexto de transporte masivo.

## Conclusiones
El proyecto permitió aplicar conceptos de aprendizaje supervisado en un caso contextualizado de transporte masivo. Se evidenció la importancia del preprocesamiento de datos, especialmente en la transformación de variables categóricas, así como la utilidad de las métricas de regresión para interpretar el comportamiento del modelo. Asimismo, se logró construir una solución funcional, reproducible y documentada, adecuada para fines académicos.

## Enlace al repositorio
[Pega aquí el enlace de tu repositorio GitHub]

## Enlace al video
[Pega aquí el enlace de tu video]

## Anexos o evidencias
En esta sección se deben insertar los pantallazos del proceso, incluyendo:
- apertura del entorno de desarrollo,
- creación de la estructura del proyecto,
- creación del dataset,
- análisis de variables,
- instalación de librerías,
- carga del dataset,
- transformación de variables,
- entrenamiento del modelo,
- métricas,
- gráfica,
- commits,
- y repositorio en GitHub.