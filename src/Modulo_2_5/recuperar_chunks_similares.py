import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()
 
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = Chroma(persist_directory="vectorstore_prueba/", embedding_function=embeddings)
 
resultados = vectorstore.similarity_search(
    "que pasa si mi conexion tarda demasiado",
    k=2,
)
for r in resultados:
    print(r.page_content)
