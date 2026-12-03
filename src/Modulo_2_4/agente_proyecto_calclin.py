from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import (AgentExecutor, create_tool_calling_agent)
from langchain_core.prompts import (ChatPromptTemplate, MessagesPlaceholder)
import select
import sys
import json
from datetime import datetime, timezone

load_dotenv()  # Carga las variables de entorno desde un archivo .env

modelo = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.7)

registro_aprobaciones = []
registro_observaciones = []

def esperar_aprobacion(mensaje: str, tiempo_limite_segundos: int = 300) -> bool:
    print(mensaje)
    listo, _, _ = select.select([sys.stdin], [], [], tiempo_limite_segundos)
    if not listo:
        return False
    respuesta = sys.stdin.readline()
    return respuesta.strip().lower() == "s"

def registrar_aprobacion(herramienta: str, argumentos: dict, aprobado: bool) -> None:
    registro_aprobaciones.append({
        "herramienta": herramienta,
        "argumentos": argumentos,
        "aprobado": aprobado,
        "momento": datetime.now().isoformat(),
    })

def registrar_observacion(herramienta: str, argumentos: dict, observacion: str) -> None:
    registro_observaciones.append({
        "herramienta": herramienta,
        "argumentos": argumentos,
        "observacion": observacion,
        "momento": datetime.now().isoformat(),
    })

def obtener_registro_aprobaciones() -> list: 
    return registro_aprobaciones   

def obtener_registro_observaciones() -> list:
    return registro_observaciones   

def registrar_traza(session_id: str, entrada: str, resultado: dict) -> None:
    registro = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "session_id": session_id,
        "entrada": entrada,
        "acciones": [
            {
                "herramienta": accion.tool,
                "argumentos": accion.tool_input,
                "observacion": observacion,
            }
            for accion, observacion in resultado.get(
                "intermediate_steps", [])
        ],
        "respuesta_final": resultado["output"]
    }

    with open("./trazas_agente.jsonl", "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(registro, ensure_ascii=False) + "\n")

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
        registrar_observacion(
            herramienta="calcular_corte_basal",
            argumentos={
                "coeficiente_sismico": coeficiente_sismico,
                "factor_importancia": factor_importancia,
                "peso_estructura_Tm": peso_estructura_Tm
            },
            observacion=f"Se calculó corte basal: {corte_basal} Tm"
        )
        return f"La Fuerza equivalente de corte en la base del edificio en Tm : {corte_basal}"
    except Exception as e:
        return f"Al intentar el cálculo ocurrio el siguiente error: {e}"

@tool
def aprobar_calculo(
    nombre_variable: str,
    valor_calculo: float, 
    valor_limite_norma: float, 
    factor_seguridad: float, 
    tipo_variable: str
    ) -> str:
    """Para la variable que se señala, se compara el valor de cálculo con el límite de la norma para un factor de seguridad dado. 
    Según el tipo de variable calculada, resistencia o tensión se efectua la comparación con el valor limite de la norma. Acción
    El resultado de la comparación requiere confirmación humana antes de aprobarse y continuar con el flujo de trabajo."""

    if valor_calculo > 0 and valor_limite_norma > 0 and factor_seguridad > 0:
        if tipo_variable.lower() == "resistencia":
            factor_trabajo = valor_calculo / valor_limite_norma
        elif tipo_variable.lower() == "tension":
            factor_trabajo = valor_limite_norma / factor_seguridad
        else:
            return "No se encontro nombre de tipo de variable válido."
    else:
        return "Los valores de cálculo, límite de norma y factor de seguridad deben ser mayores a cero."
    mensaje = (f"El agente quiere aprobar el cálculo de {nombre_variable} "
               f"si el factor de trabajo es {factor_trabajo} y el factor "
               f"de seguridad es {factor_seguridad}. ¿Aprobar? (s/n): ")
    aprobado = esperar_aprobacion(mensaje)
    registrar_aprobacion(
        herramienta="aprobar_calculo",
        argumentos={
            "nombre_variable": nombre_variable,
            "valor_calculo": valor_calculo,
            "valor_limite_norma": valor_limite_norma,
            "factor_seguridad": factor_seguridad,
            "tipo_variable": tipo_variable
        },
        aprobado=aprobado,
    )
    if not aprobado:
        return "Cálculo no aprobado por el supervisor humano."
    return f"Cálculo de {nombre_variable} aprobado por el supervisor humano."

herramientas = [buscar_en_documentacion, calcular_corte_basal, aprobar_calculo]

prompt_agente = ChatPromptTemplate.from_messages([
    ("system", "Eres un asistente que responde usando las herramientas disponibles cuando las necesites."),
    ("human", "{entrada}"),
    MessagesPlaceholder("agent_scratchpad")
])

agente = create_tool_calling_agent(modelo, herramientas, prompt_agente)

ejecutor_agente = AgentExecutor(agent=agente, tools=herramientas, verbose=True, return_intermediate_steps=True)

"""
consulta_1 = "¿Cúal el corte sismico si coeficiente sismico es 0.08, factor de importancia es 1.1 y peso de la estructura es 12 Tm"
consulta_2 = "¿Cúal es la norma que debe usarse en el diseño de una estructura de albañileria armada?"
consulta_3 = "¿Se aprueba el cálculo de corte basal si el valor calculado es 1.5, el valor limite de la norma es 2.0 y el factor de seguridad es 1.25 para una variable de tipo resistencia?"

# estudio trazas

session_id = "001"
entrada = consulta_1
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "002"
entrada = consulta_2
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "003"
entrada = consulta_3
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "004"
entrada = consulta_1
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "005"
entrada = consulta_2
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "006"
entrada = consulta_3
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "007"
entrada = consulta_1
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "008"
entrada = consulta_2
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "009"
entrada = consulta_3
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

session_id = "010"
entrada = consulta_1
config = {"configurable": {"session_id": session_id}}
resultado = ejecutor_agente.invoke({"entrada": entrada}, config)
registrar_traza(session_id, entrada, resultado)

"""


