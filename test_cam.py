import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("isOpened =", cap.isOpened())

# Essaie de forcer une résolution (souvent aide)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

while True:
    ret, frame = cap.read()
    print("ret =", ret, "frame_is_none =", (frame is None))

    if not ret or frame is None:
        # attend un peu, parfois la webcam met 1-2 secondes
        cv2.waitKey(500)
        continue

    cv2.imshow("Webcam Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
