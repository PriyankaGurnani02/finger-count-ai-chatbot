"""
Main file for AI Finger Counting Chatbot
This script captures webcam input and displays finger count.
"""

import cv2
import mediapipe as mp
from finger_counter import count_fingers   # Import custom logic

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Start webcam
cap = cv2.VideoCapture(0)

print("Press ESC to exit")

while True:
    success, frame = cap.read()

    # Flip frame for mirror effect
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process frame with MediaPipe
    results = hands.process(rgb_frame)

    finger_count = 0

    # If hand detected
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            # Draw hand landmarks
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Count fingers
            finger_count = count_fingers(hand_landmarks)

            # Display chatbot message
            message = f"Chatbot: You are showing {finger_count} finger(s)"

            cv2.putText(
                frame,
                message,
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

    # Show webcam window
    cv2.imshow("AI Finger Counting Chatbot", frame)

    # Exit on ESC key or window close
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC key
        break
    
    # Check if window was closed
    if cv2.getWindowProperty("AI Finger Counting Chatbot", cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()
