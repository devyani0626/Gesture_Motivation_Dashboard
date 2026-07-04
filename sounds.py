import pygame
import os


class SoundManager:

    def __init__(self):

        pygame.mixer.init()

        folder = "assets/sounds"

        self.sounds = {

            "ding": pygame.mixer.Sound(
                os.path.join(folder, "ding.mp3")
            ),

            "success": pygame.mixer.Sound(
                os.path.join(folder, "success.mp3")
            ),

            "goal": pygame.mixer.Sound(
                os.path.join(folder, "goal.mp3")
            ),

            "four": pygame.mixer.Sound(
                os.path.join(folder, "four.mp3")
            ),

            "ok": pygame.mixer.Sound(
                os.path.join(folder, "ok.mp3")
            )

        }

    def play(self, gesture):

        try:

            # 👍 Thumb
            if gesture == "thumbs":
                self.sounds["ding"].play()

            # ✌ Victory
            elif gesture == "trophy":
                self.sounds["success"].play()

            # 🖐 Four Fingers
            elif gesture == "four":
                self.sounds["four"].play()

            # 👌 OK
            elif gesture == "ok":
                self.sounds["ok"].play()

            # ✊ ✋ ☝ 🤙
            else:
                self.sounds["goal"].play()

        except:
            pass