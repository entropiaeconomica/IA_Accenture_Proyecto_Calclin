import json
from google.genai import types
from collections import Counter

#ejemplos de casos de prueba para el dataset de tuning
ejemplos_raw = [
    ("poste con factor de seguridad a la carga en la punta, mayor o igual a 2",
    {"categoria": "resistencia del poste a la flexion", "estado": "cumple"}),
    ("poste con factor de seguridad a la carga en la punta, menor a 2",
    {"categoria": "resistencia del poste a la flexion", "estado": "no cumple"}),
    ("poste con fundacion de hormigon y factor de seguridad al vuelco, mayor o igual a 1.5",
    {"categoria": "estabilidad del sistema poste-fundacion", "estado": "cumple"}),
    ("poste con fundacion de hormigon y factor de seguridad al vuelco, menor a 1.5",
    {"categoria": "estabilidad del sistema poste-fundacion", "estado": "no cumple"}),
    ("suelo en condicion normal y factor de seguridad a la compresion, mayor o igual a 3",
    {"categoria": "resistencia del suelo a la compresion", "estado": "cumple"}),
    ("suelo en condicion sismica y factor de seguridad a la compresion, mayor o igual a 2",
    {"categoria": "resistencia del suelo a la compresion", "estado": "cumple"}),
    ("suelo en condicion normal y factor de seguridad a la compresion, menor a 3",
    {"categoria": "resistencia del suelo a la compresion", "estado": "no cumple"}),
    ("suelo en condicion sismica y factor de seguridad a la compresion, menor a 2",
    {"categoria": "resistencia del suelo a la compresion", "estado": "no cumple"}),
    ("cable conductor aereo con factor de seguridad a la traccion, mayor o igual a 2",
    {"categoria": "resistencia de los conductores a la traccion", "estado": "cumple"}),
    ("cable conductor aereo con factor de seguridad a la traccion, menor a 2",
    {"categoria": "resistencia de los conductores a la traccion", "estado": "no cumple"}),
]

examples = [
	types.TuningExample(text_input=texto, output=json.dumps(salida, ensure_ascii=False))
	for texto, salida in ejemplos_raw
]

# funcion para chequear el balance de categorias en el dataset
def chequear_balance(ejemplos_raw: list[tuple[str, dict]], clave: str) -> Counter:
	categorias = Counter(salida[clave] for _, salida in ejemplos_raw)
	return categorias

# funcion para validar el dataset de tuning
def validar_dataset(examples: list[types.TuningExample], claves_esperadas: tuple[str, ...]) -> list[str]:
	problemas = []
	vistos = set()
	for i, ej in enumerate(examples):
		if not ej.text_input or not ej.text_input.strip():
			problemas.append(f"ejemplo {i}: text_input vacio")
		if not ej.output or not ej.output.strip():
			problemas.append(f"ejemplo {i}: output vacio")
			continue
		if ej.text_input in vistos:
			problemas.append(f"ejemplo {i}: text_input duplicado")
		vistos.add(ej.text_input)
		try:
			salida = json.loads(ej.output)
		except json.JSONDecodeError:
			problemas.append(f"ejemplo {i}: output no es JSON valido")
			continue
		for clave in claves_esperadas:
			if clave not in salida:
				problemas.append(f'ejemplo {i}: output no tiene la clave "{clave}"')
	return problemas

# lista de ejemplos construidos
print(len(examples), "ejemplos construidos")
print(examples[0])

# balance de categorias
balance = chequear_balance(ejemplos_raw, "categoria")
for categoria, cuenta in balance.most_common():
	print(f"{categoria}: {cuenta}")

# validacion del dataset
problemas = validar_dataset(examples, ("categoria", "estado"))
print(f"{len(examples)} ejemplos, {len(problemas)} problemas encontrados")
for p in problemas:
	print(" -", p)


