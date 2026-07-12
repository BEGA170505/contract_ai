import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    
    models = genai.list_models()
    for m in models:
        print(m.name, m.supported_generation_methods)
else:
    print("No API KEY")
