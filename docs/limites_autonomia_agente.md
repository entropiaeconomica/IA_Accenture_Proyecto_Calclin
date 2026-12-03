# Límites de autonomía: agente_proyecto_calclin.py

## Herramientas y nivel de riesgo

- buscar_en_documentacion: bajo (Es una herramienta de consulta que busca el código de la norma aplicable al diseño de una estructura según su materialidad principal. es decir busca información no modifica nada.)

- calcular_corte_basal: medio (Es una herramienta que calcula el corte basal sísmico, es parte de un proceso mayor. Un error en esta puede afectar otros pasos, si bien es posible corregirlo implica tiempo de trabajo.)

- aprobar_calculo: alto (Es una herramienta que verifica si el resultado de un cálculo, esta dentro de los limites que fija la normativa, un error de diseño no siempre se puede deshacer e implica costos) 

## Herramientas que requieren aprobación humana

- aprobar_calculo: Un valor fuera de los limites de la normativa, aprobado erróneamente puede afectar la estabilidad y viabilidad de una estructura y por ende un riesgo para las personas, ademas de sanciones legales por no cumplimiento de la normativa.

## Revisión de trazas

- Frecuencia: Cada 100 interacciones con una muestra de 10 casos de trazas, es decir un 10% de intensidad de muestreo, pero para interacciones donde se requiere aprobación humana, la revisión debe realizarse a todas las trazas.

- Qué se busca: Uso de la herramienta "aprobar_calculo" sin que quede registro de sus resultados (aprobación o rechazo). Uso de la herramienta "calcular_corte_basal" sin registro de observaciones para verificar que no haya casos de resultados erráticos. Respuestas del agente sin relación con lo esperado del uso de alguna de las herramientas y que pueden deberse a invenciones del agente.

## Qué hacer ante un comportamiento inesperado

- Revisar y en caso requerido modificar la documentación asociada a cada herramienta (docstring). Fijarse que sea clara, completa y que eventualmente pueda incluir algún ejemplo de uso.

- Personalizar bien las herramientas, con nombres representativos, parámetros documentados y bien tipados. 

- Revisar y modificar si es necesario la lógica asociada a alguna o a todas las herramientas segun sea el caso.