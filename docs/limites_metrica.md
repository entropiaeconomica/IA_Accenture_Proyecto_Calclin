# Límites de la métrica de evaluación

## Qué mide

Coincidencia de palabras entre una respuesta generada y una
referencia, contando repeticiones (precisión, cobertura, F1).

## Modos de falla conocidos

- Sinónimos y paráfrasis correctas puntúan bajo
- Datos incorrectos (fechas, cifras) pueden puntuar alto si el
  resto de la oración coincide.
- Negaciones ausentes casi no bajan el puntaje, aunque
  inviertan el significado.

## Muestra revisada

10 casos: los 5 con menor F1 y los 5 con mayor F1, sobre 20
respuestas generadas el 22-11-2026.


## Recomendación de uso

Usar f1 como indicador con precaución valores muy altos y valores muy bajos
pueden estar indicando la presencia de errores de falta de información relevante, 
cifras y nombres erroneos o contradicciones en la información.