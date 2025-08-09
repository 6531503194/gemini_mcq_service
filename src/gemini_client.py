import google.generativeai as genai
import os
from dotenv import load_dotenv
import time

from google.api_core.exceptions import ResourceExhausted  # this is for rate limits

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(" No API key found. Please add GEMINI_API_KEY to your .env file.")

genai.configure(api_key=API_KEY)


def get_gemini_analysis(prompt: str, model="models/gemini-2.5-flash-lite"):
    """Send prompt to Gemini and get text response."""
    model_instance = genai.GenerativeModel(model)
    response = model_instance.generate_content(prompt)
    return response.text


def get_gemini_analysis_with_retry(prompt, retries=5, delay=30, model="models/gemini-2.5-flash-lite"):
    for attempt in range(retries):
        try:
            return get_gemini_analysis(prompt, model=model)
        except ResourceExhausted:
            print(f"Rate limit hit, retrying in {delay} seconds... (Attempt {attempt + 1}/{retries})")
            time.sleep(delay)
    raise Exception("Failed after retries due to rate limits")
