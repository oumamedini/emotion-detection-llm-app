import cv2
import numpy as np
from tensorflow.keras.models import load_model

EMOTIONS = ["angry", "disgust", "fear", "happy", "sad", "surprise", "neutral"]

model = load_model("models/emotion_model.h5", compile=False)

def predict_emotion(face_bgr):
    gray = cv2.cvtColor(face_bgr, cv2.COLOR_BGR2GRAY)
    face = cv2.resize(gray, (48, 48))
    face = face / 255.0
    face = np.reshape(face, (1, 48, 48, 1))

    preds = model.predict(face, verbose=0)[0]
    idx = int(np.argmax(preds))
    return EMOTIONS[idx], float(preds[idx])
