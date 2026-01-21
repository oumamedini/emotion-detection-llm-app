import cv2
import mediapipe as mp

mp_face_detection = mp.solutions.face_detection

def detect_faces_bgr(frame_bgr, min_conf=0.5):
    """
    Entrée:
      - frame_bgr: image OpenCV (BGR)
    Sortie:
      - frame_annotated: image avec rectangle(s)
      - count: nombre de visages détectés
      - face_crop: crop BGR du premier visage (None si aucun)
    """
    if frame_bgr is None:
        return None, 0, None

    frame_annotated = frame_bgr.copy()
    frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)

    h, w, _ = frame_bgr.shape
    face_crop = None
    count = 0

    with mp_face_detection.FaceDetection(
        model_selection=0,
        min_detection_confidence=min_conf
    ) as face_detection:
        results = face_detection.process(frame_rgb)

    if results and results.detections:
        for det in results.detections:
            box = det.location_data.relative_bounding_box

            x = int(box.xmin * w)
            y = int(box.ymin * h)
            bw = int(box.width * w)
            bh = int(box.height * h)

            # sécuriser limites
            x = max(0, x)
            y = max(0, y)
            bw = min(w - x, bw)
            bh = min(h - y, bh)

            # rectangle
            cv2.rectangle(frame_annotated, (x, y), (x + bw, y + bh), (0, 255, 0), 2)

            # crop du visage (premier visage seulement)
            face_crop = frame_bgr[y:y + bh, x:x + bw].copy()

            count += 1
            break  # on prend un seul visage pour simplifier

    return frame_annotated, count, face_crop
