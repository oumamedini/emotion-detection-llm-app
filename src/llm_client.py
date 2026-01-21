import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def build_prompt(emotion: str, user_text: str = "") -> str:
    return f"""
Tu es un assistant bienveillant et encourageant.
Emotion détectée: {emotion}.
Contexte utilisateur (si présent): {user_text}

Génère un message court (2-4 phrases), empathique, et utile.
- Si l'émotion est sad/fear/angry: rassure, propose une petite action simple (respiration, pause, parler à quelqu'un).
- Si l'émotion est happy: encourage et renforce le positif.
- Évite le ton médical. Pas de diagnostic.
"""

def generate_with_llm(emotion: str, user_text: str = "") -> str:
    prompt = build_prompt(emotion, user_text)

    # Responses API (recommandé pour nouveaux projets)
    resp = client.responses.create(
        model="gpt-4o-mini",
        instructions="Tu écris en français simple, chaleureux, et respectueux.",
        input=prompt,
    )
    return resp.output_text.strip()
