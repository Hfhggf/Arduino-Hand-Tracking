import argparse
import time
from contextlib import ExitStack
from gestures import finger_states, encode


def main():
    parser = argparse.ArgumentParser(description='Five independent LEDs controlled by hand tracking')
    parser.add_argument('--port', default='COM3')
    parser.add_argument('--camera', type=int, default=0)
    parser.add_argument('--demo', action='store_true', help='Run without Arduino')
    args = parser.parse_args()
    import cv2
    import mediapipe as mp
    import serial
    cap = cv2.VideoCapture(args.camera)
    try:
        if not cap.isOpened():
            raise RuntimeError('Cannot open camera')
        with ExitStack() as stack:
            board = None if args.demo else stack.enter_context(serial.Serial(args.port, 9600, write_timeout=1))
            if board:
                time.sleep(2)
            hands = stack.enter_context(mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7))
            previous = None
            candidate = None
            repeats = 0
            last_sent = 0.0
            stable = (False,) * 5
            try:
                while True:
                    ok, frame = cap.read()
                    if not ok:
                        break
                    result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                    state = (False,) * 5
                    if result.multi_hand_landmarks:
                        hand = result.multi_hand_landmarks[0]
                        mp.solutions.drawing_utils.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                        h, w = frame.shape[:2]
                        state = finger_states([(p.x*w, p.y*h, p.z*w) for p in hand.landmark])
                    if state == candidate:
                        repeats += 1
                    else:
                        candidate, repeats = state, 1
                    if repeats >= 3 or not result.multi_hand_landmarks:
                        stable = state
                    now = time.monotonic()
                    if stable != previous or now-last_sent >= 0.5:
                        if board:
                            board.write(encode(stable))
                        previous, last_sent = stable, now
                    for i, active in enumerate(stable):
                        cv2.circle(frame, (25+i*35, 25), 11, (0, 220, 0) if active else (80,80,80), -1)
                    cv2.imshow('Hand Tracking - Q to quit', frame)
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        break
            finally:
                if board:
                    try:
                        board.write(encode((False,)*5))
                    except serial.SerialException:
                        pass
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
