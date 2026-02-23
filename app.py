from fastapi import FastAPI, UploadFile, File
from generarQuiz import generar_examen_de_pdf
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://127.0.0.1:5500','http://localhost:5500'],
    allow_credentials=True,
    allow_methods=['POST'],
    allow_headers=['*']
)

@app.post("/generar-quiz")
async def generar_quiz_endpoint(file:UploadFile = File(...),topic: str="general"):
    #1. Guardar el PDF temporalmente
    with open(f"temp_{file.filename}","wb") as f:
        f.write(await file.read())
        
    #2. Llamar a nuestra función de LangChain
    json_resultado = generar_examen_de_pdf(f"temp_{file.filename}",topic)
    
    #3. FastAPI convierte esto a JSON automaticamente al responder
    return json_resultado

#o solo esto=> uvicorn app:app --reload

if __name__=="__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)
    