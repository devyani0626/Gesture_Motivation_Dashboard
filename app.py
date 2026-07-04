import cv2
import time

from camera import Camera
from gesture_detector import GestureDetector
from images import ImageManager
from sounds import SoundManager
from ui import DashboardUI
from quotes import get_quote


# ==========================================
# Initialize
# ==========================================

camera = Camera()

detector = GestureDetector()

images = ImageManager()

sounds = SoundManager()

ui = DashboardUI()

current_quote = get_quote("welcome")

last_gesture = ""

last_sound_time = 0

previous_time = time.time()


# ==========================================
# Main Loop
# ==========================================

while True:

    frame = camera.get_frame()

    if frame is None:
        break

    # Detect Gesture
    frame, gesture = detector.detect(frame)

    # Create Dashboard
    dashboard = ui.create_dashboard()

    # -----------------------------
    # Draw UI
    # -----------------------------

    ui.draw_logo(dashboard)

    ui.draw_title(dashboard)

    ui.draw_camera(dashboard, frame)

    ui.draw_clock(dashboard)

    # -----------------------------
    # Gesture Image
    # -----------------------------

    image = images.get_image(gesture)

    ui.draw_image(
        dashboard,
        image
    )

    ui.draw_gesture(
        dashboard,
        gesture
    )

    # -----------------------------
    # Update Quote + Sound
    # -----------------------------

    if gesture != last_gesture:

        current_quote = get_quote(
            gesture
        )

        if time.time() - last_sound_time > 1:

            sounds.play(gesture)

            last_sound_time = time.time()

        last_gesture = gesture

    ui.draw_quote(
        dashboard,
        current_quote
    )

    ui.draw_status(
        dashboard,
        gesture
    )

    # -----------------------------
    # FPS Counter
    # -----------------------------

    current_time = time.time()

    fps = int(
        1 / (current_time - previous_time)
    )

    previous_time = current_time

    cv2.putText(

        dashboard,

        f"FPS : {fps}",

        (1220, 80),

        cv2.FONT_HERSHEY_SIMPLEX,

        0.7,

        (0,255,0),

        2

    )

    # -----------------------------
    # Footer
    # -----------------------------

    ui.draw_footer(
        dashboard
    )

    # -----------------------------
    # Show Dashboard
    # -----------------------------

    cv2.imshow(

        "Gesture Controlled Motivation Dashboard",

        dashboard

    )

    key = cv2.waitKey(1)

    if key == ord("q"):
        break


camera.release()

cv2.destroyAllWindows()