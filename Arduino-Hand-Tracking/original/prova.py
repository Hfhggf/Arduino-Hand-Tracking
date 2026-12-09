import cv2
import mediapipe as mp
import serial
import time

# Inizializza la comunicazione seriale con Arduino
arduino = serial.Serial('COM3', 9600)  # Sostituisci 'COM5' con la tua porta corretta
time.sleep(2)

# Inizializza Mediapipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

def detect_hand_gesture(results):
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Ottieni i punti di riferimento per le punte delle dita e le basi delle dita
            finger_tips = [
                hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP],
                hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP],
                hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP],
                hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP],
                hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP]
            ]

            finger_bases = [
                hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_CMC],
                hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_MCP],
                hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_MCP],
                hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_MCP],
                hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_MCP]
            ]

            # Calcola la distanza verticale tra le punte e le basi delle dita
            distances = [
                abs(tip.y - base.y) for tip, base in zip(finger_tips, finger_bases)
            ]

            # Regola la soglia in base all'esperienza
            closed_threshold = 0.07
            open_threshold = 0.15
            
            closed_fingers = sum(1 for distance in distances if distance < closed_threshold)
            open_fingers = sum(1 for distance in distances if distance > open_threshold)

            # Stabilisci una logica per determinare se la mano è chiusa o aperta
            if closed_fingers >= 3:
                return 'closed'
            elif open_fingers >= 3:
                return 'open'

    return 'none'

cap = cv2.VideoCapture(0)
previous_gesture = None
debounce_time = 0.5  # Tempo di debounce in secondi
last_change_time = time.time()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.GaussianBlur(frame, (5, 5), 0)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    gesture = detect_hand_gesture(results)

    current_time = time.time()
    
    # Implementa il debounce per la variazione dello stato
    if gesture != previous_gesture and (current_time - last_change_time) > debounce_time:
        if gesture == 'open':
            arduino.write(b'1')
            print("Mano aperta, LED acceso")
        elif gesture == 'closed':
            arduino.write(b'0')
            print("Mano chiusa, LED spento")

        previous_gesture = gesture
        last_change_time = current_time

    cv2.imshow('Rilevamento Mano', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
hands.close()
