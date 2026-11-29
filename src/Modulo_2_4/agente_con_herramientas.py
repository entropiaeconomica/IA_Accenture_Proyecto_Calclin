from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import (AgentExecutor, create_tool_calling_agent)
from langchain_core.prompts import (ChatPromptTemplate, MessagesPlaceholder)

load_dotenv()  # Carga las variables de entorno desde un archivo .env

modelo = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.7)

@tool
def buscar_en_documentacion(consulta: str) -> str:
    """
    Entrega el código de la norma chilena aplicable al diseño 
    de una estructura según su materialidad principal, madera, 
    hormigon, acero o albañileria. Usar cuando el usuario pregunta 
    sobre una norma especifica.
    """
    normas = {
        "madera": "NCh 1198, diseño y cálculo estructural de madera",
        "hormigon armado": "NCh 430, requisitos de diseño y cálculo para estructuras de hormigón armado",
        "albañileria reforzada": "NCh 2123, diseño y cálculo de muros de albañilería reforzada",
        "albañileria armada": "NCh 1928, diseño y cálculo de muros de albañilería armada",
        "acero": "NCh 427, norma principal de diseño y cálculo de estructuras de acero",
    }
    for clave, texto in normas.items():
        try:
            if clave in consulta.lower():
                return texto
        except KeyError:
            return "No encontré información para esa consulta."

@tool
def calcular_corte_basal(
    coeficiente_sismico: float,
    factor_importancia:float,
    peso_estructura_Tm:float
    ) -> str:
    """
    Calcula la fuerza sísmica horizontal en la base de una estructura. 
    Usar cuando la pregunta se relaciona con corte basal sismico en un edificio.
    """
    try:
        corte_basal = coeficiente_sismico * factor_importancia * 1.25 * peso_estructura_Tm
        return f"La Fuerza equivalente de corte en la base del edificio en Tm : {corte_basal}"
    except Exception as e:
        return f"Al intentar el cálculo ocurrio el siguiente error: {e}"

herramientas = [buscar_en_documentacion, calcular_corte_basal]

prompt_agente = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente que responde usando las herramientas disponibles cuando las necesites."),
    ("human", "{entrada}"),
    MessagesPlaceholder("agent_scratchpad")
])

agente = create_tool_calling_agent(modelo, herramientas, prompt_agente)

ejecutor_agente = AgentExecutor(agent=agente, tools=herramientas, verbose=True, return_intermediate_steps=True)

resultado_uno = ejecutor_agente.invoke({"entrada": "¿Cúal es la norma que debe usarse en el diseño de una estructura de albañileria armada?"})
print(resultado_uno["output"][0]["text"])
for accion, observacion in resultado_uno["intermediate_steps"]:
    print(accion.tool, accion.tool_input, "->", observacion)

resultado_dos = ejecutor_agente.invoke({"entrada": ("¿Cúal el corte sismico si coeficiente sismico es 0.08, "
                                                    "factor de importancia es 1.1 y peso de la estructura es 12 Tm")})
print(resultado_dos["output"][0]["text"])
for accion, observacion in resultado_dos["intermediate_steps"]:
    print(accion.tool, accion.tool_input, "->", observacion)



