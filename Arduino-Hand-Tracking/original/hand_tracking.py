import cv2
import mediapipe as mp
import serial
import time

# Inizializza la comunicazione seriale con Arduino
arduino = serial.Serial('COM3', 9600)  # Assicurati che la porta sia corretta
time.sleep(2)  # Aspetta che la connessione si stabilisca

# Inizializza Mediapipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Disegna lo scheletro della mano
            mp.solutions.drawing_utils.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Riconoscimento delle dita
            fingers = []

            # Pollice
            thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
            thumb_ip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP]
            thumb_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_MCP]

            # Controlla se il pollice è aperto
            thumb_open = (thumb_tip.y < thumb_ip.y) and (thumb_tip.y < thumb_mcp.y) and (thumb_tip.x > thumb_ip.x)
            fingers.append(thumb_open)

            # Indice
            index_open = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].y < hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_DIP].y
            fingers.append(index_open)

            # Medio
            middle_open = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y < hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_DIP].y
            fingers.append(middle_open)

            # Anulare
            ring_open = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP].y < hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_DIP].y
            fingers.append(ring_open)

            # Mignolo
            pinky_open = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP].y < hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_DIP].y
            fingers.append(pinky_open)

            print("Finger Status:", fingers)

            # Accendi o spegni i LED in base allo stato delle dita
            if all(not finger for finger in fingers):  # Se tutte le dita sono chiuse
                arduino.write(b'0')  # Spegni tutti i LED
            else:
                for i, finger in enumerate(fingers):
                    if finger:  # Se la i-esima dita è aperta
                        arduino.write(str(i + 1).encode())  # Invia il numero del LED da accendere
                    else:
                        arduino.write(b'0')  # Invia il comando per spegnere i LED

    cv2.imshow('Rilevamento Mano', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
hands.close()