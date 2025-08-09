import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("No GEMINI_API_KEY found in environment variables.")

genai.configure(api_key=API_KEY)

def test_gemini():
    model = "models/gemini-2.5-flash-lite"
    prompt = "Write 3 simple practice questions about Python programming."
    model_instance = genai.GenerativeModel(model)
    response = model_instance.generate_content(prompt)
    print("Gemini API Response:\n", response.text)

if __name__ == "__main__":
    test_gemini()

