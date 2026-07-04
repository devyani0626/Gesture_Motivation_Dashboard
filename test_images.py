import cv2
import numpy as np
from images import ImageManager

manager = ImageManager()

gestures = [
    "welcome",
    "thumbs",
    "fist",
    "focus",
    "trophy"
]

index = 0

cv2.namedWindow("Gesture Images", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Gesture Images", 900, 700)


def overlay_png(background, overlay, x, y):
    """Overlay PNG image with transparency"""

    if overlay.shape[2] < 4:
        background[y:y+overlay.shape[0], x:x+overlay.shape[1]] = overlay
        return background

    b, g, r, a = cv2.split(overlay)

    rgb = cv2.merge((b, g, r))

    mask = a.astype(float) / 255

    h, w = rgb.shape[:2]

    for c in range(3):
        background[y:y+h, x:x+w, c] = (
            mask * rgb[:, :, c]
            + (1 - mask) * background[y:y+h, x:x+w, c]
        )

    return background


while True:

    # Dark dashboard background
    canvas = np.full((700, 900, 3), (35, 35, 35), dtype=np.uint8)

    # Title
    cv2.putText(
        canvas,
        "Gesture Controlled Motivation Dashboard",
        (120, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2,
    )

    img = manager.get_image(gestures[index])

    # Resize image
    img = cv2.resize(img, (250, 250))

    h, w = img.shape[:2]

    x = (900 - w) // 2
    y = 140

    overlay_png(canvas, img, x, y)

    # Gesture Name
    cv2.putText(
        canvas,
        gestures[index].upper(),
        (x + 30, 450),
        cv2.FONT_HERSHEY_DUPLEX,
        1,
        (0, 255, 255),
        2,
    )

    # Instructions
    cv2.putText(
        canvas,
        "Press N : Next Gesture",
        (260, 620),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (220, 220, 220),
        2,
    )

    cv2.putText(
        canvas,
        "Press Q : Exit",
        (330, 660),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (220, 220, 220),
        2,
    )

    cv2.imshow("Gesture Images", canvas)

    key = cv2.waitKey(0)

    if key == ord("n"):
        index = (index + 1) % len(gestures)

    elif key == ord("q"):
        break

cv2.destroyAllWindows()