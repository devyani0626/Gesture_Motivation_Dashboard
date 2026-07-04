import cv2

class Camera:

    def __init__(self):
        self.cap = cv2.VideoCapture(0)

        self.cap.set(3, 1280)   # Width
        self.cap.set(4, 720)    # Height

    def get_frame(self):

        success, frame = self.cap.read()

        if success:
            return frame

        return None

    def release(self):
        self.cap.release()