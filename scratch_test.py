import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def test():
    prompt = """
    Analiza este texto de prueba y devuelve un JSON con:
    - "test": "ok"
    """
    try:
        # Probemos gemini-2.5-flash con response_mime_type="application/json"
        print("Probando gemini-2.5-flash...")
        model = genai.GenerativeModel(
            "gemini-2.5-flash",
            generation_config={"response_mime_type": "application/json"}
        )
        response = model.generate_content(prompt)
        print("Respuesta:", response.text)
        print("Parseado JSON:", json.loads(response.text))
    except Exception as e:
        print("Error con gemini-2.5-flash:", e)

    try:
        # Probemos gemini-2.0-flash con response_mime_type="application/json"
        print("\nProbando gemini-2.0-flash...")
        model = genai.GenerativeModel(
            "gemini-2.0-flash",
            generation_config={"response_mime_type": "application/json"}
        )
        response = model.generate_content(prompt)
        print("Respuesta:", response.text)
        print("Parseado JSON:", json.loads(response.text))
    except Exception as e:
        print("Error con gemini-2.0-flash:", e)

if __name__ == "__main__":
    test()
