# QuizGameBackend

## Descripción General

Este backend permite generar exámenes tipo quiz a partir de archivos PDF usando inteligencia artificial (OpenAI GPT-3.5/4). El sistema extrae el contenido relevante del PDF, genera preguntas con 5 opciones (solo una correcta) y entrega el resultado en formato JSON. Puede ser usado desde un frontend (por ejemplo, una web) o directamente para pruebas locales.

## Características
- Procesa archivos PDF y extrae información relevante.
- Genera quizzes de 3 preguntas sobre un tema específico.
- Cada pregunta tiene 5 opciones, solo una es correcta.
- Responde en formato JSON estructurado.
- Permite integración con frontend vía HTTP POST.

## Requisitos
- Python 3.10+
- Clave de API de OpenAI (variable de entorno `OPENAI_API_KEY`)
- Dependencias del archivo `requirements.txt`

## Instalación y Configuración
1. **Clona el repositorio y entra a la carpeta:**
   ```bash
   git clone <repo-url>
   cd QuizGameBackend
   ```
2. **Crea y activa un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   # En Windows
   venv\Scripts\activate
   # En Linux/Mac
   source venv/bin/activate
   ```
3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configura la clave de OpenAI:**
   - Crea un archivo `.env` en la raíz y agrega:
     ```env
     OPENAI_API_KEY=tu_clave_openai
     ```

## Uso desde el Frontend (conexión HTTP)
1. **Inicia el backend:**
   ```bash
   uvicorn app:app --reload
   ```
2. **Desde el frontend** (por ejemplo, usando JavaScript o Postman):
   - Realiza un POST a `http://localhost:8000/generar-quiz` con un archivo PDF y el parámetro `topic` (tema de interés).
   - Ejemplo de petición con `fetch` en JS:
     ```js
     const formData = new FormData();
     formData.append('file', archivoPDF);
     formData.append('topic', 'tema de interés');
     fetch('http://localhost:8000/generar-quiz', {
       method: 'POST',
       body: formData
     })
     .then(r => r.json())
     .then(data => console.log(data));
     ```

## Uso Local (sin frontend)
Puedes probar la generación de quiz directamente ejecutando el script `generarQuiz.py`:

```bash
python generarQuiz.py
```

Asegúrate de modificar la ruta del PDF y el tema en el bloque `if __name__ == "__main__":` dentro de `generarQuiz.py`.

## Notas
- El backend acepta archivos PDF y un tema (`topic`) para enfocar las preguntas.
- El resultado es una lista de preguntas con opciones, en formato JSON.
- Si solo quieres probar la generación de quiz sin frontend ni backend, puedes modificar y ejecutar `generarQuiz.py` directamente.

## Estructura de Respuesta JSON
```json
[
  {
    "question": "...",
    "answers": [
      {"text": "...", "correct": true},
      {"text": "...", "correct": false},
      ...
    ]
  },
  ...
]
```

## Autor
- Desarrollado por Muñoz Joel
