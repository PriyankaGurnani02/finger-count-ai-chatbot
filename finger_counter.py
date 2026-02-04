"""
Contains logic to count number of raised fingers
"""

# Finger tip landmark IDs from MediaPipe
TIP_IDS = [4, 8, 12, 16, 20]


def count_fingers(hand_landmarks):
    """
    Counts raised fingers based on landmark positions.
    Returns number of fingers raised.
    """

    fingers = []

    # ----- Thumb -----
    # Thumb moves sideways, so compare x coordinates
    if hand_landmarks.landmark[TIP_IDS[0]].x < hand_landmarks.landmark[TIP_IDS[0] - 1].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # ----- Other Fingers -----
    # Other fingers move vertically, so compare y coordinates
    for i in range(1, 5):
        if hand_landmarks.landmark[TIP_IDS[i]].y < hand_landmarks.landmark[TIP_IDS[i] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)
