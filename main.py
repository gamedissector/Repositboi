from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import openai
import os
import tempfile

app = FastAPI()

# Allow all origins for MVP
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_text_from_pdf(file_bytes):
    text = ""
    pdf = fitz.open(stream=file_bytes, filetype="pdf")
    for page in pdf:
        text += page.get_text()
    return text

def extract_text_from_image(file_bytes):
    image = Image.open(io.BytesIO(file_bytes))
    return pytesseract.image_to_string(image)

@app.post("/process_file/")
async def process_file(file: UploadFile = File(...)):
    content = await file.read()

    # Determine file type
    if file.filename.lower().endswith(".pdf"):
        text = extract_text_from_pdf(content)
    elif file.filename.lower().endswith((".png", ".jpg", ".jpeg")):
        text = extract_text_from_image(content)
    elif file.filename.lower().endswith(".txt"):
        text = content.decode("utf-8")
    else:
        return {"error": "Unsupported file format"}

    # AI: Convert notes into Anki-style flashcards
    prompt = f"""
    Convert the following study notes into JSON containing Anki flashcards.
    Each flashcard must have a 'front' and a 'back'.
    Notes:
    {text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    ai_output = response.choices[0].message["content"]

    return {"flashcards": ai_output}
