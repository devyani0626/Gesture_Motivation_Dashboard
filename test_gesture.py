import cv2

from camera import Camera
from gesture_detector import GestureDetector

camera = Camera()
detector = GestureDetector()

while True:

    frame = camera.get_frame()

    if frame is None:
        break

    frame, gesture = detector.detect_gesture(frame)

    cv2.putText(
        frame,
        f"Gesture : {gesture}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Gesture Test", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()