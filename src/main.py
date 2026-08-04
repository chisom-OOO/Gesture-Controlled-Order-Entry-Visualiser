import cv2
import time
import statistics
from collections import deque
import mediapipe as mp
from gesture import detect_gesture
from display import draw_overlay
from orders import get_position, get_realised_pnl, get_entry_price, update_position, get_trade_log, get_price

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

def run():
    cap = cv2.VideoCapture(0)
    latencies = deque(maxlen=500)  # bigger window = more stable percentile estimates

    with mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7) as hands:
        frame_count = 0
        current_price = 0
        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                break
            frame = cv2.flip(frame, 1)

            start = time.perf_counter()

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = hands.process(rgb)
            gesture = 'none'
            if result.multi_hand_landmarks:
                for hand_landmarks in result.multi_hand_landmarks:
                    mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                    gesture = detect_gesture(hand_landmarks)

            update_position(gesture)

            end = time.perf_counter()
            latency_ms = (end - start) * 1000
            latencies.append(latency_ms)

            colour = (255,255,255)
            if gesture == 'pinch':
                colour = (0, 255, 0)
            elif gesture == 'spread':
                colour = (0, 0, 255)
            cv2.putText(frame, f'Gesture: {gesture.upper()}', (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, colour, 2)

<<<<<<< HEAD
            cv2.putText(frame, f'Latency: {latency_ms:.1f} ms', (10, 80),
=======
            cv2.putText(frame, f'Latency: {latency_ms:.1f} ms', (10, 400),
>>>>>>> eb16178 (Switch price feed to BTC-USD, add latency benchmarking, fix entry price display)
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

            frame_count += 1
            if frame_count % 60 == 0 or current_price == 0:
                current_price = get_price()
            entry_price = get_entry_price()
            position = get_position()
            frame = draw_overlay(frame, position, entry_price, current_price, get_realised_pnl())
            cv2.imshow("Hand Tracker", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()

    if len(latencies) >= 2:
        data = sorted(latencies)
        avg = sum(data) / len(data)
        p50, p95, p99 = statistics.quantiles(data, n=100)[49], statistics.quantiles(data, n=100)[94], statistics.quantiles(data, n=100)[98]
        print(f"\n--- Gesture->Signal Latency (n={len(data)} frames) ---")
        print(f"avg: {avg:.2f} ms | p50: {p50:.2f} ms | p95: {p95:.2f} ms | p99: {p99:.2f} ms")
        print(f"min: {data[0]:.2f} ms | max: {data[-1]:.2f} ms")

<<<<<<< HEAD
if __name__ == "__main__":
    run()

=======
>>>>>>> eb16178 (Switch price feed to BTC-USD, add latency benchmarking, fix entry price display)
if __name__ == "__main__":
    run()