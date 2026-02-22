import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
from schemas import Quiz

load_dotenv()

openai_key = os.getenv('OPENAI_API_KEY')

def generar_examen_de_pdf(ruta_pdf,tema_interes):
    print("---1. Procesando PDF ---")
    loader = PyPDFLoader(ruta_pdf)
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    
    print("--- 2. Creando Base de Datos Vectorial (Indexando) ---")
    # Convertimos texto a números y guardamos en Chroma (en memoria temporal)
    vectorstore = Chroma.from_documents(documents=splits,embedding=OpenAIEmbeddings(api_key=openai_key))
    retriever = vectorstore.as_retriever(search_kwargs={"k":3}) #Traer los 3 fragmentos mas relevantes
    
    print(f"--- 3. Recuperando información sobre: {tema_interes} ---")
    relevant_docs = retriever.invoke(tema_interes)
    context_text = "\n\n".join([doc.page_content for doc in relevant_docs])
    
    print("--- 4. Generando Preguntas con IA ---")
    # Configurar el modelo (usamos gpt-3.5-turbo o gpt-4o si tienes acceso)
    model = ChatOpenAI(temperature=0,model="gpt-3.5-turbo")
    
    #Configurar el parser para obligar al formato JSON
    parser = JsonOutputParser(pydantic_object=Quiz)
    
    #El Prompt: La instruccion maestra
    prompt_template = PromptTemplate(
        template="""
        Eres un profesor experto creando exámenes técnicos.
        Basado EXCLUSIVAMENTE en el siguiente contexto extraído de un documento PDF, 
        genera un examen de 3 preguntas sobre el tema: "{topic}".
        
        Requisitos obligatorios:
        1. Cada pregunta debe tener exactamente 5 opciones.
        2. Solo una opción debe ser correcta (correct: true).
        3. Devuelve la respuesta ÚNICAMENTE en formato JSON válido.
        
        Contexto:
        {context}
        
        Formato de salida:
        {format_instructions}
        """,
        input_variables=["topic","context"],
        partial_variables={"format_instructions":parser.get_format_instructions()}
    )
    
    #Crear la cadena (Chain)
    chain = prompt_template | model | parser
    
    #Ejecutar
    resultado = chain.invoke({"topic":tema_interes,"context":context_text})
    
    #Limpieza: Borrar vectores de memoria
    vectorstore.delete_collection()
    
    return resultado['quiz_data'] #Devolvemos la lista limpia

if __name__=="__main__":
    try:
        preguntas = generar_examen_de_pdf("Data Mining CRISP.pdf","Pasos de la metodologia crisp")
        import json
        print(json.dumps(preguntas,indent=2,ensure_ascii=False))
        
    except Exception as e:
        print(f"Error: {e}")

