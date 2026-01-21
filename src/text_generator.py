import os
from openai import OpenAI

MODEL = "gpt-4o-mini"


def generate_message_with_memory(emotion: str, user_text: str, history: list):
    """
    history = [(role, content), ...]  role ∈ {"user","assistant"}
    """
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return "Je suis là avec toi. Tu veux m’en dire un peu plus ?"

    client = OpenAI(api_key=api_key)

    system_msg = (
        "Tu es un assistant émotionnel bienveillant. "
        "Réponds en français simple, 2 à 4 phrases. "
        "Pas de diagnostic médical."
    )

    messages = [{"role": "system", "content": system_msg}]

    # Mémoire
    for role, content in history:
        if role in ("user", "assistant"):
            messages.append({"role": role, "content": content})

    # Message courant
    current = f"""
Emotion détectée: {emotion}
Contexte utilisateur: {user_text}

Génère un message empathique et utile.
- sad / fear / angry → rassurer + action simple
- happy → encourager + question ouverte
"""
    messages.append({"role": "user", "content": current.strip()})

    try:
        resp = client.responses.create(
            model=MODEL,
            input=messages
        )
        return (resp.output_text or "").strip()
    except Exception:
        return "Je suis là avec toi. On peut en parler tranquillement."
