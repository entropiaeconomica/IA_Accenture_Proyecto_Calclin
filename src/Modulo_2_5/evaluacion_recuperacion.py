from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from datetime import date

load_dotenv()

# 1. Conjunto de evaluacion
casos_evaluacion = [
	{"pregunta": "cual es la máxima carga que puedo aplicar a un poste si su carga de rotura es 350 Kg", 
    "ids_relevantes": {"doc0"}},
	{"pregunta": "que factor de seguridad asegura la estabilidad de un poste cimentado en terreno arcilloso",
 	"ids_relevantes": {"doc1"}},
	{"pregunta": "puedo aplicar 2 kg/cm2 a un suelo con capacidad portante 3 Kg/cm2 durante un sismo",
 	"ids_relevantes": {"doc2"}},
	{"pregunta": "un cable con hielo puede soportar 1500 kg si su tensión de ruptura es de 2000 kg",
 	"ids_relevantes": {"doc3"}},
    {"pregunta": "es seguro un conductor aéreo a 6 m sobre el suelo",
    "ids_relevantes": {"doc4"}},
    {"pregunta": "es competente un suelo que soporta una carga igual a la mitad de su capacidad portante", 
    "ids_relevantes": {"doc2"}},
    {"pregunta": "es seguro un conductor aéreo con hielo cuya mínima distancia al suelo es 7 m",
    "ids_relevantes": {"doc4"}},
    {"pregunta": "esta dentro de la norma un poste diseñado con factor de seguridad de 3",
    "ids_relevantes": {"doc0", "doc1"}},    
]

K = 3  # cuantos chunks recupera el retriever y cuantos evalua la funcion

def precision_at_k(ids_recuperados, ids_relevantes):
	"""Fraccion de los ids recuperados que son relevantes (0.0 si no hay ninguno)."""
	if not ids_recuperados:
		return 0.0
	acertados = [i for i in ids_recuperados if i in ids_relevantes]
	return len(acertados) / len(ids_recuperados)

def recall_at_k(ids_recuperados, ids_relevantes):
	"""Fraccion de los ids relevantes que se recuperaron (None si el caso no tiene ninguno)."""
	if not ids_relevantes:
		return None
	acertados = [i for i in ids_recuperados if i in ids_relevantes]
	return len(acertados) / len(ids_relevantes)

def promediar(valores):
	"""Promedio que ignora los None y evita dividir por cero."""
	validos = [v for v in valores if v is not None]
	return sum(validos) / len(validos) if validos else 0.0

def evaluar_recuperacion(retriever, casos, k=3):
	"""Corre cada caso contra el retriever real y promedia precision y recall."""
	resultados = []
	for caso in casos:
		chunks = retriever.invoke(caso["pregunta"])
		ids_recuperados = [c.id for c in chunks][:k]
		p = precision_at_k(ids_recuperados, caso["ids_relevantes"])
		r = recall_at_k(ids_recuperados, caso["ids_relevantes"])
		resultados.append({"pregunta": caso["pregunta"], "precision": p, "recall": r})
 
	precision_promedio = promediar(x["precision"] for x in resultados)
	recall_promedio = promediar(x["recall"] for x in resultados)
	return resultados, precision_promedio, recall_promedio

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = Chroma(persist_directory="vectorstore/", embedding_function=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": K})
 
resultados, precision_promedio, recall_promedio = evaluar_recuperacion(
	retriever, casos_evaluacion, k=K
)

for r in resultados:
	recall_txt = "n/a" if r["recall"] is None else f"{r['recall']:.2f}"
	print(f"{r['precision']:.2f}  {recall_txt}  {r['pregunta']}")
print(f"\npromedio -> precision: {precision_promedio:.3f}  recall: {recall_promedio:.3f}")

with open("resultados_evaluacion.txt", "w", encoding="utf-8") as archivo:
	archivo.write(f"Fecha: {date.today()}\n")
	archivo.write(f"Configuracion: k={K}, chunk_size=200, chunk_overlap=30\n\n")
	for r in resultados:
		recall_txt = "n/a" if r["recall"] is None else f"{r['recall']:.2f}"
		archivo.write(f"{r['precision']:.2f}  {recall_txt}  {r['pregunta']}\n")
	archivo.write(
    	f"\npromedio -> precision: {precision_promedio:.3f}  recall: {recall_promedio:.3f}\n"
	)
print("Resultados guardados en resultados_evaluacion.txt")
