import cv2
import os


class ImageManager:

    def __init__(self):

        folder = "assets/images"

        self.images = {

            "thumbs": self.load(os.path.join(folder, "thumbs.png")),

            "fist": self.load(os.path.join(folder, "fist.png")),

            "welcome": self.load(os.path.join(folder, "welcome.png")),

            "focus": self.load(os.path.join(folder, "focus.png")),

            "index": self.load(os.path.join(folder, "index.png")),

            "trophy": self.load(os.path.join(folder, "trophy.png")),

            "call": self.load(os.path.join(folder, "call.png")),

            # Temporary images
            "four": self.load(os.path.join(folder, "focus.png")),

            "ok": self.load(os.path.join(folder, "focus.png")),

            "unknown": self.load(os.path.join(folder, "logo.png"))
        }

    def load(self, path):

        img = cv2.imread(path, cv2.IMREAD_UNCHANGED)

        return img

    def get_image(self, gesture):

        return self.images.get(
            gesture,
            self.images["unknown"]
        )