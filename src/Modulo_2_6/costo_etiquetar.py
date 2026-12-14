def estimar_costo_de_etiquetar(numero_ejemplos, minutos_por_ejemplo, costo_por_hora):
	horas_trabajadas = (numero_ejemplos * minutos_por_ejemplo) / 60
	costo_etiquetar = horas_trabajadas * costo_por_hora
	return horas_trabajadas, costo_etiquetar

# Estimación de costo para 8 ejemplos a 5 minutos por ejemplo bien etiquetado, costo por hora de $25
horas, costo = estimar_costo_de_etiquetar(8, 5, 25)
print(f"{horas:.2f} horas, costo aprox ${costo:.2f}")

# el mismo calculo, para un dataset de produccion de 200 ejemplos
horas2, costo2 = estimar_costo_de_etiquetar(200, 5, 25)
print(f"{horas2:.2f} horas, aprox ${costo2:.2f}")
print(f"factor de crecimiento en horas: {horas2 / horas:.1f}x, para 25x mas ejemplos")

# afinar un modelo con un dataset de 500 ejemplos. Etiquetar cada ejemplo con cuidado toma 4 minutos.
# la hora de trabajo se paga a 20 dólares. Además, el 20 % de los ejemplos (elegidos al azar) debe pasar por 
# una segunda revisión de 2 minutos cada uno.
# primero calculamos el costo de etiquetar los 500 ejemplos
horas3, costo3 = estimar_costo_de_etiquetar(500, 4, 20)
print(f"{horas3:.2f} horas, aprox ${costo3:.2f}")
# luego calculamos el costo de la segunda revisión del 20% de los ejemplos
numero_ejemplos_revision = 500 * 0.2
horas4, costo4 = estimar_costo_de_etiquetar(numero_ejemplos_revision, 2, 20)
print(f"{horas4:.2f} horas, aprox ${costo4:.2f}")
# finalmente sumamos los costos y horas de etiquetado y revisión
horas_totales = horas3 + horas4
costo_total = costo3 + costo4
print(f"Total: {horas_totales:.2f} horas, aprox ${costo_total:.2f}")



