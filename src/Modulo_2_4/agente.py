from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent

load_dotenv()

@tool
def buscar_en_documentacion(consulta: str) -> str:
    """Busca información relevante en la
    documentación interna del producto.
    Usar cuando la pregunta es sobre cómo
    funciona algo del sistema."""
    documentacion = {
        "reintentos": (
            "El cliente reintenta hasta 3 veces "
            "ante un TimeoutError, con espera "
            "creciente."
        ),
        "costos": (
            "El costo se calcula a partir de "
            "totalTokenCount, según la tarifa "
            "vigente."
        ),
    }
    for clave, texto in documentacion.items():
        if clave in consulta.lower():
            return texto
    return (
        "No se encontró información sobre esa "
        "consulta en la documentación."
    )

@tool
def calcular(expresion: str) -> str:
    """Evalúa una expresión aritmética simple,
    como '340 + 215'. Usar cuando la pregunta
    requiere un cálculo numérico."""
    permitido = set("0123456789+-*/(). ")
    if not set(expresion) <= permitido:
        return "Expresión no permitida."
    try:
        return str(eval(expresion))
    except Exception as e:
        return f"Error al evaluar la expresión: {e}"

prompt_agente = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente que responde preguntas usando las herramientas cuando las necesites."),
    ("human", "{entrada}"),
    MessagesPlaceholder("agent_scratchpad")
])

modelo = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.7)
herramientas = [buscar_en_documentacion, calcular]
agente = create_tool_calling_agent(modelo, herramientas, prompt=prompt_agente)
ejecutor_agente = AgentExecutor(
    agent=agente, 
    tools=herramientas, 
    verbose=True, 
    return_intermediate_steps=True
)

resultado = ejecutor_agente.invoke({"entrada": "¿Cuánto es 340 más 215?"})
for accion, observacion in resultado["intermediate_steps"]:
    print(accion.tool, accion.tool_input, "->", observacion)

#resultado_1 = ejecutor_agente.invoke({"entrada": "¿Cuántas veces reintenta el cliente ante un error?"})
#print(resultado_1["output"][0]["text"])

#resultado_2 = ejecutor_agente.invoke({"entrada": "¿Cuántas veces reintenta el cliente, y cuánto sería eso multiplicado por 2?"})
#print(resultado_2["output"][0]["text"])
