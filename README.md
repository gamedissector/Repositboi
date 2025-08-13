# AI Anki Flashcard MVP

This backend:
- Accepts PDF, image, or text files
- Extracts text via OCR or parsing
- Sends text to OpenAI to make Anki-style flashcards
- Returns JSON you can use in Thunkable

## Deploy on Render
1. Create new Web Service on Render
2. Connect your GitHub repo
3. Set environment variable: OPENAI_API_KEY
4. Start command: uvicorn main:app --host 0.0.0.0 --port 10000
