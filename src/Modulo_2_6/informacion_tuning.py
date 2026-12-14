try:
	from google.genai import types
except ImportError:
	raise SystemExit("No se pudo importar google.genai. Ejecuta: pip install google-genai")
 
try:
	print("Modos de tuning disponibles:")
	for modo in types.TuningMode:
		print(" ", modo)
	print()
	print("Tamanios de adapter disponibles (solo aplica a PEFT):")
	for tamanio in types.AdapterSize:
		print(" ", tamanio)
except AttributeError as e:
	raise SystemExit(f"Tu versión del SDK no expone este tipo: {e}. Actualiza con: pip install -U google-genai")

for campo in ["epoch_count", "learning_rate_multiplier", "batch_size"]:
	try:
		descripcion = types.CreateTuningJobConfig.model_fields[campo].description
		print(campo, "->", descripcion)
	except KeyError:
		print(campo, "-> este campo no existe en tu versión del SDK")

print("Estados posibles de un trabajo de tuning:")
for estado in types.JobState:
	print(" ", estado)
