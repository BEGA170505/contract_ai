import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def analyze_contract_with_ai(text):
    if not GEMINI_API_KEY:
        return {
            "summary": "Error: API Key de Gemini no configurada.",
            "risks_detected": [],
            "risk_level": "Desconocido",
            "contract_type": "Desconocido",
            "feasibility": "No se pudo determinar debido a la falta de configuración."
        }

    prompt = f"""
    Eres un abogado experto analizando un contrato. 
    A continuación se proporciona el texto extraído del contrato.
    Necesito que me devuelvas un análisis estructurado ÚNICAMENTE en formato JSON válido.
    Las claves del JSON deben ser exactamente:
    - "summary": (String) Un resumen breve y claro de qué trata el contrato.
    - "risks_detected": (Lista de Strings) Lista de riesgos específicos encontrados, cláusulas abusivas o puntos de atención.
    - "risk_level": (String) Debe ser exactamente "Bajo", "Medio" o "Alto".
    - "contract_type": (String) El tipo de contrato (ej. Arrendamiento, Servicios, Laboral, Compraventa, etc.).
    - "feasibility": (String) Una explicación clara de si recomiendas o es factible firmar el contrato basado en los riesgos y por qué.

    Texto del contrato:
    {text}
    """

    try:
        model = genai.GenerativeModel(
            "gemini-2.5-flash",
            generation_config={"response_mime_type": "application/json"}
        )
        response = model.generate_content(prompt)
        
        result_json = response.text
        # Parsear el JSON
        analysis = json.loads(result_json)
        
        return {
            "summary": analysis.get("summary", "Sin resumen disponible."),
            "risks_detected": analysis.get("risks_detected", []),
            "risk_level": analysis.get("risk_level", "Desconocido"),
            "contract_type": analysis.get("contract_type", "Desconocido"),
            "feasibility": analysis.get("feasibility", "No determinado.")
        }
    except Exception as e:
        print(f"Error al llamar a Gemini: {e}")
        return {
            "summary": "Ocurrió un error al analizar el contrato con la IA.",
            "risks_detected": [f"Error: {str(e)}"],
            "risk_level": "Alto",
            "contract_type": "Desconocido",
            "feasibility": "Revisar manualmente. Hubo un error de procesamiento."
        }