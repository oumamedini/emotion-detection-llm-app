# Emotion App (Streamlit + Face + LLM + Mémoire + n8n Email)
# Emotion Detection App with LLM

## Description
Application de détection d’émotions faciales utilisant la webcam.
Un LLM réel (GPT-4o-mini) génère des messages empathiques selon l’émotion détectée.
Un système de notification email est géré via n8n.

## Technologies
- Python
- OpenCV
- MediaPipe
- Streamlit
- OpenAI API (LLM réel)
- n8n (Webhook + Email)
- SQLite

## Fonctionnalités
- Détection faciale en temps réel
- Classification des émotions
- Génération de texte par LLM
- Mémoire de conversation par utilisateur
- Notification email en cas d’émotion négative

## Installation
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

## Prérequis
- Python 3.11
- Une clé OpenAI dans la variable d’environnement:
  - Windows (PowerShell):
    setx OPENAI_API_KEY "TA_CLE_API"
  (puis redémarrer VS Code)

## Installation
Dans le dossier du projet:
1) Créer et activer l’environnement:
   py -3.11 -m venv .venv
   .venv\Scripts\activate

2) Installer les dépendances:
   pip install --upgrade pip
   pip install streamlit mediapipe opencv-python numpy openai requests

## Lancer l’application
Toujours avec (.venv) activé:
python -m streamlit run app.py

## Lancer n8n (Docker)
Dans un autre terminal:
docker run -it --rm -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n

Puis ouvrir:
http://localhost:5678

## Workflow n8n (idée)
Webhook (POST) -> IF (sad/angry/fear) -> Send Email
