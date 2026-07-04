from cvzone.HandTrackingModule import HandDetector


class GestureDetector:

    def __init__(self):

        self.detector = HandDetector(
            maxHands=1,
            detectionCon=0.85
        )

        self.previous = "unknown"
        self.current = "unknown"
        self.counter = 0
        self.required_frames = 5

    def detect(self, frame):

        hands, frame = self.detector.findHands(frame)

        gesture = "unknown"

        if hands:

            hand = hands[0]

            fingers = self.detector.fingersUp(hand)

            # Debug (comment this line after testing)
            # print(fingers)

            # 👍 Thumb
            if fingers[0] == 1 and sum(fingers[1:]) == 0:
                gesture = "thumbs"

            # ✊ Fist
            elif sum(fingers) == 0:
                gesture = "fist"

            # ✋ Open Palm
            elif fingers == [1,1,1,1,1]:
                gesture = "welcome"

            # ☝ Index
            elif fingers == [0,1,0,0,0]:
                gesture = "index"

            # ✌ Victory
            elif fingers == [0,1,1,0,0]:
                gesture = "trophy"

            # 🤙 Call Me
            elif fingers == [1,0,0,0,1]:
                gesture = "call"

            # 🖐 Four Fingers
            elif fingers == [0,1,1,1,1]:
                gesture = "four"

            # 👌 OK (best possible with fingersUp)
            elif fingers == [1,1,0,0,0]:
                gesture = "ok"

            # 🤟 Rock
            elif fingers == [1,1,0,0,1]:
                gesture = "rock"

            else:
                gesture = "unknown"

        # -------- Gesture Stabilizer --------

        if gesture == self.previous:
            self.counter += 1
        else:
            self.counter = 0
            self.previous = gesture

        if self.counter >= self.required_frames:
            self.current = gesture

        return frame, self.current