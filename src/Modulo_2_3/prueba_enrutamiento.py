from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnablePassthrough

load_dotenv()
modelo = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

"""
Ejemplo uso de funciones RunnableBranch, RunnablePassthrough
mensaje puede ser pregunta, queja o sujerencia

paso_de_entrada = RunnablePassthrough()
resultado = paso_de_entrada.invoke({"mensaje": "pregunta"})
print(resultado)

bifurcacion = RunnableBranch(
    (lambda x : x["mensaje"] == "pregunta", lambda x : "esta es una pregunta"),
    (lambda x : x["mensaje"] == "queja", lambda x : "esta es una queja"),
    lambda x : "esta es una sujerencia"
)
respuesta = bifurcacion.invoke({"mensaje": "pregunta"})
print(respuesta)

paso_de_entrada = RunnablePassthrough.assign(categoria = paso_clasificacion)
resultado = paso_de_entrada.invoke({"mensaje": "La app se cierra cada vez que subo una foto."})
print(resultado)
"""

# La pieza que decide: un paso de clasificación con una respuesta normalizada
plantilla_clasificacion = PromptTemplate.from_template(
    "Clasifica el siguiente mensaje de soporte en una sola "
    "palabra: pregunta, queja o sugerencia. Responde solo "
    "con esa palabra.\n\n{mensaje}"
)
paso_clasificacion = plantilla_clasificacion | modelo | StrOutputParser() |(lambda texto: texto.strip().lower())

# Las tres rutas posibles
cadena_pregunta = (
    PromptTemplate.from_template(
        "Responde esta pregunta técnica con precisión:\n\n{mensaje}"
    )
    | modelo
    | StrOutputParser()
)

cadena_queja = (
    PromptTemplate.from_template(
        "Responde a esta queja con empatía, reconociendo el "
        "problema antes de ofrecer una solución:\n\n{mensaje}"
    )
    | modelo
    | StrOutputParser()
)

cadena_sugerencia = (
    PromptTemplate.from_template(
        "Agradece esta sugerencia y explica cómo se evaluará "
        "dentro del producto:\n\n{mensaje}"
    )
    | modelo
    | StrOutputParser()
)

# RunnableBranch: bifurcar según la clasificación
bifurcacion = RunnableBranch(
    (lambda x: x["categoria"] == "queja", cadena_queja),
    (lambda x: x["categoria"] == "sugerencia", cadena_sugerencia),
    cadena_pregunta,
)

# RunnablePassthrough: diccionario de entrada a la bifurcación
paso_de_entrada = RunnablePassthrough.assign(categoria = paso_clasificacion)

# Conectando la clasificación con la bifurcación
cadena_enrutamiento = paso_de_entrada | bifurcacion

#1 Entrada
entrada = {"mensaje": "La app se cierra cada vez que subo una foto."}
print(entrada)

#2 Prompt
prompt = plantilla_clasificacion.invoke(entrada)
print(prompt)

# Paso_clasificacion
categoria = paso_clasificacion.invoke(entrada)
print(categoria)

# Paso entrada
resultado = paso_de_entrada.invoke(entrada)
print(resultado)

# Respuesta
respuesta = cadena_enrutamiento.invoke(entrada)
print(respuesta)





