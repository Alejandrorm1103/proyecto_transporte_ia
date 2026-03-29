# Descripción del dataset

El presente dataset fue diseñado para simular el comportamiento de un sistema de transporte masivo y servir como base para un modelo de aprendizaje supervisado orientado a la predicción del tiempo estimado de viaje.

## Variable objetivo
**tiempo_viaje**: representa el tiempo total estimado del recorrido, expresado en minutos. Esta es la variable que el modelo intentará predecir.

## Variables predictoras

**origen**: punto o zona desde la cual inicia el viaje dentro del sistema de transporte masivo.

**destino**: punto o zona hacia la cual se dirige el viaje.

**hora**: hora del día en la que se realiza el desplazamiento. Esta variable puede influir en la duración del trayecto debido a horas pico o baja demanda.

**dia_semana**: día en que se realiza el viaje. Permite identificar variaciones de movilidad según el comportamiento semanal.

**clima**: condición climática reportada al momento del viaje, por ejemplo, soleado, nublado o lluvioso. El clima puede afectar la velocidad del sistema y la afluencia de usuarios.

**cantidad_pasajeros**: número estimado de pasajeros presentes en el sistema o en el trayecto considerado. Un mayor volumen de usuarios puede generar congestión y aumentar el tiempo de viaje.

**transbordo**: indica si el trayecto requiere cambio de línea o conexión entre rutas.
- 0: no hay transbordo
- 1: sí hay transbordo

## Tipo de problema
Este proyecto corresponde a un problema de aprendizaje supervisado de tipo regresión, ya que se busca predecir un valor numérico continuo: el tiempo estimado de viaje.