import streamlit as st
import numpy as np
import cv2
from datetime import datetime

from src.face_detect import detect_faces_bgr
from src.text_generator import generate_message_with_memory
from src.database import (
    init_db, add_log, get_logs,
    add_chat_message, get_recent_chat,
    clear_chat, get_last_email_ts, set_last_email_ts
)
from src.notifier import notify_n8n
from src.rules import is_down, can_send_email

# (optionnel) vrai modèle émotion
try:
    from src.emotion_model import predict_emotion
    HAS_EMOTION_MODEL = True
except Exception:
    HAS_EMOTION_MODEL = False


st.set_page_config(page_title="Emotion App", layout="wide")
st.title("Emotion App – Face → Emotion → LLM → Mémoire → Email")

init_db()

# -------- LOGIN --------
user_id = st.text_input("Nom utilisateur")

if not user_id:
    st.stop()

st.success(f"Connecté en : {user_id}")

if st.button("Reset conversation (ce user)"):
    clear_chat(user_id)
    st.success("Conversation supprimée")
    st.rerun()

# -------- OPTIONS --------
st.subheader("Options")
use_n8n = st.checkbox("Activer notification Email (n8n)", value=False)
webhook_url = ""
if use_n8n:
    webhook_url = st.text_input("URL Webhook n8n (test ou prod)")

user_text = st.text_input("Exprime-toi en 1 phrase (optionnel)")

st.divider()

# -------- CAMERA --------
img = st.camera_input("Prendre une photo")

if img is not None:
    np_img = np.frombuffer(img.getvalue(), np.uint8)
    frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    frame_box, nb_faces, face_crop = detect_faces_bgr(frame)
    st.image(frame_box, channels="BGR")
    st.write(f"Visages détectés : {nb_faces}")

    if face_crop is not None:
        # Emotion
        if HAS_EMOTION_MODEL:
            emotion, score = predict_emotion(face_crop)
        else:
            emotion, score = "neutral", 1.0

        st.write(f"Emotion : **{emotion}** | score = {round(score,2)}")

        # ---- Mémoire ----
        add_chat_message(user_id, "user", user_text if user_text else f"(emotion={emotion})")
        history = get_recent_chat(user_id, limit=8)

        message = generate_message_with_memory(emotion, user_text, history)
        add_chat_message(user_id, "assistant", message)

        st.subheader("Message généré")
        st.write(message)

        # Historique émotions
        add_log(user_id, emotion, float(score), message)

        # ---- Notification n8n ----
        if use_n8n and webhook_url:
            if is_down(emotion, score, threshold=0.75):
                last_ts = get_last_email_ts(user_id)
                if can_send_email(last_ts, cooldown_minutes=10):
                    payload = {
                        "user_id": user_id,
                        "emotion": emotion,
                        "score": float(score),
                        "message": message,
                        "timestamp": datetime.now().isoformat(timespec="seconds")
                    }
                    ok = notify_n8n(webhook_url, payload)
                    if ok:
                        set_last_email_ts(user_id, datetime.now().isoformat(timespec="seconds"))
                        st.warning("📩 Email envoyé via n8n")
                    else:
                        st.error("❌ Erreur envoi n8n")
                else:
                    st.info("⏳ Cooldown actif (email déjà envoyé récemment)")

st.divider()

# -------- HISTORIQUE EMOTIONS --------
st.subheader("Historique émotions")
logs = get_logs(user_id, limit=10)
for ts, emo, sc, msg in logs:
    st.write(f"🕒 {ts} | {emo} ({round(sc,2)}) → {msg}")

# -------- CONVERSATION --------
st.subheader("Mémoire de conversation")
chat = get_recent_chat(user_id, limit=12)
for role, content in chat:
    if role == "user":
        st.write(f"🧑 {content}")
    else:
        st.write(f"🤖 {content}")
