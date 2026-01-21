import cv2
import time

def get_frame():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    # Forcer MJPG (souvent règle les problèmes sur Windows)
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        cap.release()
        return None

    # Warm-up: lire quelques frames (important)
    frame = None
    for _ in range(15):
        ret, frame = cap.read()
        time.sleep(0.03)
        if ret and frame is not None and frame.max() > 10:
            break

    cap.release()
    return frame
