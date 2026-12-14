from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

corpus = ["La carga horizontal de rotura aplicada cerca de la punta del poste debe ser al menos el " 
          "doble de su carga nominal de trabajo.",
          "Las fundaciones de los postes deberán resistir el volcamiento con un coeficiente de "
          "seguridad mínimo de 1,5, debiendo proyectarse de acuerdo con la naturaleza y resistencia "
          "del terreno.", 
          "Bajo condición estática el factor de seguridad (FS) de la capacidad portante del suelo "
          "como mínimo debe ser 3,0, bajo condición sísmica se admite su reducción hasta un mínimo de 2,0", 
          "Bajo condiciones de viento máximo y temperatura mínima, la tensión mecánica de los conductores "
          "debe ser menor al 50 por ciento de la tensión de ruptura, y con hielo menor al 70 por ciento de "
          "la tensión de ruptura.", 
          "La altura libre mínima entre el conductor en flecha máxima y el suelo debe ser 6,5 m, más 0,01 m "
          "por cada kV de exceso sobre 23 KV."] 

metadatas = [
    {"fuente": "NCh 2012"}, 
    {"fuente": "Pliegos SEC RPTD N° 11 y RPTD N° 13"}, 
    {"fuente": "NCh 1508"}, 
    {"fuente": "Pliegos SEC RPTD N° 11 y RPTD N° 13"},  
    {"fuente": "Pliego SEC RPTD N° 07"}
]

ids = [f"doc{i}" for i in range(len(corpus))]

splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=30)
chunks = splitter.create_documents(corpus, metadatas=metadatas)
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    ids=ids,
    persist_directory="vectorstore/",
)
print(f"Reindexados {len(chunks)} chunks en vectorstore/, ahora con metadata e ids")



