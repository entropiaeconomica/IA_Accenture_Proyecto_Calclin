# Servicio RAG "Calclin" de Verificación Normativa Estructural

Servicio basado en **RAG (Retrieval-Augmented Generation)** que valida si los valores, dimensiones y especificaciones técnicas obtenidas en el diseño teórico de una estructura cumplen con los requisitos mínimos o límites establecidos en la normativa estructural vigente.

## Funciones principales

1. **Indexación inicial (`indexar_corpus`)**
   Indexa un corpus inicial con especificaciones que indica la normativa estructural vigente y que debe cumplir todo diseño.  Almacena esta base de conocimiento localmente, para ser consultada en cualquier momento frente a una consulta del usuario a fin de recuperar, los registros mas significativos de la base que ayuden al modelo de inteligencia artificial generativa a responder la consulta de diseño hecha por el usuario.

2. **Lectura de la base de conocimiento (`ver_database`)**
   Lista los documentos indexados en la base local. Cada registro contiene:
   - **Texto:** una idea completa (restricción, requisito o limitación normativa para una situación específica).
   - **Fuente:** la referencia exacta desde donde se extrajo el fragmento (norma, capítulo, artículo, tabla, etc.).

3. **Incorporación incremental (`agregar_documentos`)**
   Añade nuevos fragmentos normativos a la base de datos local sin alterar ni sobrescribir los documentos ya almacenados.

4. **Eliminación por identificador (`borrar_documentos`)**
   Borra un documento específico de la base de datos a partir de su **ID (número identificador)**.

5. **Evaluación de recuperación (`evaluar_recuperacion`)**
   Calcula métricas de **precisión y exactitud** sobre la selección de documentos recuperados frente a una consulta del usuario, con el fin de mejorar el contexto enviado al modelo generativo y determinar si la consulta normativa puede responderse de forma confiable.

6. **Consulta y dictamen normativo (`procesar_consulta`)**
   Función principal del servicio: combina los datos del diseño teórico con los fragmentos normativos recuperados vía RAG para que un modelo de IA generativa emita un dictamen estructurado sobre si el diseño cumple o no con la normativa vigente.
   