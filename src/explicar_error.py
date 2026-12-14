def explicar_error(error):
    mensaje = str(error)
    if "API key" in mensaje or "401" in mensaje or "403" in mensaje:
        return "Problema de autenticación: revisa GEMINI_API_KEY en tu archivo .env."
    if "429" in mensaje or "RESOURCE_EXHAUSTED" in mensaje:
        return "Cuota o límite de peticiones agotado: espera unos minutos y reintenta."
    if "Connection" in mensaje or "timed out" in mensaje:
        return "Problema de conexión: revisa tu internet y vuelve a intentarlo."
    return "Error inesperado: " + mensaje
 
ejemplos = [
	Exception("400 INVALID_ARGUMENT. API key not valid. Please pass a valid API key."),
	Exception("429 RESOURCE_EXHAUSTED. Quota exceeded for this project."),
	Exception("Connection reset by peer"),
]
for ejemplo in ejemplos:
	print(explicar_error(ejemplo))
