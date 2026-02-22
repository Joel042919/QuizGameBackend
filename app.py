from fastapi import FastAPI, UploadFile, File
from generarQuiz import generar_examen_de_pdf

app = FastAPI()

@app.post("/generar-quiz")
async def generar_quiz_endpoint(file:UploadFile = File(...),topic: str="general"):
    #1. Guardar el PDF temporalmente
    with open(f"temp_{file.filename}","wb") as f:
        f.write(await file.read())
        
    #2. Llamar a nuestra función de LangChain
    json_resultado = generar_examen_de_pdf(f"temp_{file.filename}",topic)
    
    #3. FastAPI convierte esto a JSON automaticamente al responder
    return json_resultado