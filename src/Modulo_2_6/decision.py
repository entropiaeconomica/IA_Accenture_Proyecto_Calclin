respuestas_mi_caso = {
	"informacion_cambia_seguido": True,
	"problema_de_formato_o_tono": True,
	"dataset_grande_y_de_calidad": False,
	"presupuesto_limitado_o_iterar_rapido": True,
	"necesita_multiples_variantes": True,
}

print("=============================================================================")
print("PASO 1: el metodo de decision se aplica a mi caso")
print("=============================================================================")

def recomendar_estrategia(respuestas):
	puntos = {"RAG": 0, "Fine-tuning completo": 0, "PEFT": 0}
	if respuestas["informacion_cambia_seguido"]:
		puntos["RAG"] += 3
	if respuestas["problema_de_formato_o_tono"]:
		puntos["PEFT"] += 2
		puntos["Fine-tuning completo"] += 1
	if respuestas["dataset_grande_y_de_calidad"]:
		puntos["Fine-tuning completo"] += 2
		puntos["PEFT"] += 1
	if respuestas["presupuesto_limitado_o_iterar_rapido"]:
		puntos["RAG"] += 2
		puntos["PEFT"] += 1
	if respuestas["necesita_multiples_variantes"]:
		puntos["PEFT"] += 2
	maximo = max(puntos.values())
	ganadoras = [tecnica for tecnica, p in puntos.items() if p == maximo]
	return puntos, ganadoras

if any(valor is None for valor in respuestas_mi_caso.values()):
	raise SystemExit("Completa las cinco respuestas con True o False antes de continuar.")
puntos, ganadoras = recomendar_estrategia(respuestas_mi_caso)
print(puntos)
print("candidatas:", ganadoras)

print("=============================================================================")
print("PASO 2: genera el esqueleto del documento que explica la decision de personalizacion")
print("=============================================================================")

def generar_esqueleto_decision(problema, puntos, ganadoras):
	empate = len(ganadoras) > 1
	lineas = []
	lineas.append("# Decision de personalizacion")
	lineas.append("")
	lineas.append("## 1. El problema")
	lineas.append(problema)
	lineas.append("")
	lineas.append("## 2. Resultado del metodo de decision")
	for tecnica, p in sorted(puntos.items(), key=lambda x: -x[1]):
		lineas.append(f"- {tecnica}: {p} puntos")
	if empate:
		lineas.append("")
		lineas.append(f"**Empate entre: {', '.join(ganadoras)}**")
	lineas.append("")
	lineas.append("## 3. Tecnica elegida y por que")
	if empate:
		lineas.append(
        	"[COMPLETAR: el puntaje no resolvio el empate solo -- "
        	"justifica aqui con criterio propio]"
    	)
	else:
		lineas.append(f"[COMPLETAR: por que {ganadoras[0]} responde mejor a este caso]")
	lineas.append("")
	lineas.append("## 4. Que necesitarias para ejecutarla")
	lineas.append(
    	"[COMPLETAR: corpus faltante, o cantidad de ejemplos etiquetados que faltan]"
	)
	return "\n".join(lineas)
 
esqueleto = generar_esqueleto_decision(
	# Reemplaza este texto por la descripcion de tu propio problema
	"""La revision del diseño de una estructura para que se ajuste a los criterios y limites indicados en 
	las normas vigentes, requiere contar con un formato de respuesta del modelo claro y especifico, 
	donde se indique el elemento o parte de estructura calificada junto a su grado de cumplimiento o no 
	de lo indicado en la normativa""",
	puntos,
	ganadoras,
)
print(esqueleto)
 
with open("./docs/decision_personalizacion.md", "w", encoding="utf-8") as f:
	f.write(esqueleto)

