import cv2
import numpy as np

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

ret, frame = cap.read()
print("ret:", ret, "shape:", frame.shape, "dtype:", frame.dtype)
print("min:", frame.min(), "max:", frame.max(), "mean:", frame.mean())

cv2.imwrite("frame.jpg", frame)
print("Saved frame.jpg")

cap.release()
