import cv2
import mediapipe as mp
import numpy as np

# 1. Initialize MediaPipe with your specific versions
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.8,
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils

# Custom Styles: White Dots, Red Lines
landmark_style = mp_draw.DrawingSpec(color=(255, 255, 255), thickness=2, circle_radius=3)
connection_style = mp_draw.DrawingSpec(color=(0, 0, 255), thickness=3)

# 2. Canvas & Painting Settings
canvas = np.zeros((480, 640, 3), np.uint8)
draw_color = (255, 0, 255)  # Starting color: Purple
px, py = 0, 0 

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    # UI: Color Selection Boxes
    cv2.rectangle(img, (10, 10), (120, 80), (255, 0, 0), -1)   # Blue
    cv2.rectangle(img, (130, 10), (240, 80), (0, 255, 0), -1)  # Green
    cv2.rectangle(img, (250, 10), (360, 80), (0, 0, 255), -1)  # Red
    cv2.rectangle(img, (500, 10), (630, 80), (255, 255, 255), -1) # Eraser
    cv2.putText(img, "ERASE", (530, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,0), 2)

    # 3. Process Frame
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    # Gesture Logic
    if results.multi_hand_landmarks:
        # Check if BOTH hands are present to CLEAR screen
        if len(results.multi_hand_landmarks) == 2:
            canvas = np.zeros((480, 640, 3), np.uint8)
            cv2.putText(img, "CANVAS CLEARED", (200, 250), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 3)

        for hand_lms in results.multi_hand_landmarks:
            lm = hand_lms.landmark
            # Get Index (8) and Middle (12) tips
            x1, y1 = int(lm[8].x * w), int(lm[8].y * h)
            x2, y2 = int(lm[12].x * w), int(lm[12].y * h)

            # Check if fingers are up (Comparing Tip Y to Joint Y)
            index_up = lm[8].y < lm[6].y
            middle_up = lm[12].y < lm[10].y

            # SELECTION MODE (2 Fingers Up)
            if index_up and middle_up:
                px, py = 0, 0 # Reset line start
                if y1 < 80:
                    if 10 < x1 < 120: draw_color = (255, 0, 0)
                    elif 130 < x1 < 240: draw_color = (0, 255, 0)
                    elif 250 < x1 < 360: draw_color = (0, 0, 255)
                    elif 500 < x1 < 630: draw_color = (0, 0, 0) # Black acts as eraser on canvas
                cv2.circle(img, (x1, y1), 15, draw_color, cv2.FILLED)

            # DRAWING MODE (Only Index Up)
            elif index_up:
                if px == 0 and py == 0:
                    px, py = x1, y1
                
                cv2.line(canvas, (px, py), (x1, y1), draw_color, 10)
                px, py = x1, y1
            else:
                px, py = 0, 0

            # Draw Red and White Landmarks
            mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS, landmark_style, connection_style)

    # 4. Merge Canvas with Video Feed
    # We turn the canvas into a mask to overlay colors onto the video frame
    img_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, img_inv = cv2.threshold(img_gray, 20, 255, cv2.THRESH_BINARY_INV)
    img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, img_inv)
    img = cv2.bitwise_or(img, canvas)

    cv2.imshow("Air Canva 2026", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()