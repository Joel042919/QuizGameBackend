from pydantic import BaseModel, Field
from typing import List

#1. Opción respuesta
class AnswerOption(BaseModel):
    text: str = Field(description="El texto de la opción de respuesta")
    correct: bool = Field(description="True si es la respuesta correcta, False si no")
    
    
#2. Pregunta completa
class QuizQuestion(BaseModel):
    question: str = Field(description="El enunciado de la pregunta")
    answers: List[AnswerOption] = Field(description="Una lista de exactamente 5 opciones de respuesta")
    
#3. Contenedor final
class Quiz(BaseModel):
    quiz_data: List[QuizQuestion]
