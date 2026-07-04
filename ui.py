import cv2
import numpy as np
import os
import textwrap
from datetime import datetime


class DashboardUI:

    def __init__(self):

        self.width = 1400
        self.height = 800

        self.logo = cv2.imread(
            "assets/images/logo.png",
            cv2.IMREAD_UNCHANGED
        )

    # -----------------------------
    # Dashboard Background
    # -----------------------------

    def create_dashboard(self):

        dashboard = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        dashboard[:] = (22, 25, 32)

        # Camera Section
        cv2.rectangle(dashboard, (25, 90), (690, 590), (55, 60, 70), -1)

        # Right Panel
        cv2.rectangle(dashboard, (730, 90), (1370, 760), (38, 42, 52), -1)

        return dashboard

    # -----------------------------
    # Logo
    # -----------------------------

    def draw_logo(self, dashboard):

        if self.logo is None:
            return

        logo = self.logo.copy()

        if logo.shape[2] == 4:
            logo = cv2.cvtColor(
                logo,
                cv2.COLOR_BGRA2BGR
            )

        logo = cv2.resize(logo, (70, 70))

        dashboard[10:80, 20:90] = logo

    # -----------------------------
    # Title
    # -----------------------------

    def draw_title(self, dashboard):

        cv2.putText(
            dashboard,
            "Gesture Motivation Dashboard",
            (110, 55),
            cv2.FONT_HERSHEY_DUPLEX,
            1,
            (255, 255, 255),
            2
        )

    # -----------------------------
    # Camera
    # -----------------------------

    def draw_camera(self, dashboard, frame):

        frame = cv2.resize(frame, (640, 480))

        dashboard[100:580, 35:675] = frame

        cv2.rectangle(
            dashboard,
            (35, 100),
            (675, 580),
            (0, 255, 255),
            2
        )

    # -----------------------------
    # Gesture Image
    # -----------------------------

    def draw_image(self, dashboard, image):

        if image is None:
            return

        if image.shape[2] == 4:
            image = cv2.cvtColor(
                image,
                cv2.COLOR_BGRA2BGR
            )

        h, w = image.shape[:2]

        scale = min(220 / w, 220 / h)

        nw = int(w * scale)
        nh = int(h * scale)

        image = cv2.resize(image, (nw, nh))

        x = 940 + (220 - nw) // 2
        y = 120 + (220 - nh) // 2

        dashboard[y:y+nh, x:x+nw] = image

        cv2.rectangle(
            dashboard,
            (930, 110),
            (1170, 350),
            (0, 255, 255),
            2
        )

    # -----------------------------
    # Gesture Text
    # -----------------------------

    def draw_gesture(self, dashboard, gesture):

        cv2.putText(
            dashboard,
            "Detected Gesture",
            (850, 400),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (180, 180, 180),
            2
        )

        cv2.putText(
            dashboard,
            gesture.upper(),
            (900, 445),
            cv2.FONT_HERSHEY_DUPLEX,
            1.2,
            (0, 255, 255),
            3
        )

    # -----------------------------
    # Quote Box
    # -----------------------------

    def draw_quote(self, dashboard, quote):

        cv2.rectangle(
            dashboard,
            (760, 490),
            (1340, 700),
            (55, 60, 70),
            -1
        )

        cv2.putText(
            dashboard,
            "Motivation",
            (790, 525),
            cv2.FONT_HERSHEY_DUPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        wrapped = textwrap.wrap(
            quote,
            width=32
        )

        y = 570

        for line in wrapped:

            cv2.putText(
                dashboard,
                line,
                (790, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.72,
                (220, 220, 220),
                2
            )

            y += 35

    # -----------------------------
    # Clock
    # -----------------------------

    def draw_clock(self, dashboard):

        current = datetime.now().strftime("%d %b %Y   %I:%M:%S %p")

        cv2.putText(
            dashboard,
            current,
            (920, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    # -----------------------------
    # Status
    # -----------------------------

    def draw_status(self, dashboard, gesture):

        color = (0, 255, 0)

        if gesture == "unknown":
            color = (0, 0, 255)

        cv2.circle(
            dashboard,
            (45, 735),
            8,
            color,
            -1
        )

        cv2.putText(
            dashboard,
            f"Status : {gesture.upper()}",
            (65, 742),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # -----------------------------
    # Footer
    # -----------------------------

    def draw_footer(self, dashboard):

        cv2.putText(
            dashboard,
            "Press Q to Exit",
            (1120, 785),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (170, 170, 170),
            2
        )