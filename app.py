import cv2
import mediapipe as mp
import time
import pygame
import numpy as np   # ✅ IMPORTANT

# -------- CONFIG --------
AUDIO_FILE = "audio.mp3"
EYE_CLOSED_THRESHOLD = 0.2
CLOSED_TIME = 2
COOLDOWN = 5
# ------------------------

# 🔊 INIT AUDIO (optimized for mp3)
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
pygame.mixer.music.load(AUDIO_FILE)

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

cap = cv2.VideoCapture(0)

sleep_start = None
last_play_time = 0

# -------- FUNCTION: Eye Ratio --------
def get_eye_ratio(landmarks, eye_indices, w, h):
    points = [(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in eye_indices]

    v = abs(points[1][1] - points[5][1])
    h_dist = abs(points[0][0] - points[3][0])

    return v / h_dist if h_dist != 0 else 0

# -------- FUNCTION: DRAW EYE SHAPE --------
def draw_eye_shape(frame, landmarks, eye_indices, w, h):
    points = [(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in eye_indices]

    pts = np.array(points, dtype=np.int32)
    pts = cv2.convexHull(pts)

    #  Outline
    cv2.polylines(frame, [pts], True, (0, 0, 255), 3)

    #  Glow effect
    overlay = frame.copy()
    cv2.fillPoly(overlay, [pts], (0, 0, 255))
    cv2.addWeighted(overlay, 0.3, frame, 0.7, 0, frame)

# Mediapipe eye landmarks
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

print(" Sleep Detection Started... Press 'q' to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            landmarks = face_landmarks.landmark

            left_ratio = get_eye_ratio(landmarks, LEFT_EYE, w, h)
            right_ratio = get_eye_ratio(landmarks, RIGHT_EYE, w, h)

            eye_ratio = (left_ratio + right_ratio) / 2

            if eye_ratio < EYE_CLOSED_THRESHOLD:
                if sleep_start is None:
                    sleep_start = time.time()

                elapsed = time.time() - sleep_start

                if elapsed > CLOSED_TIME:
                    # 🔴 ALERT TEXT
                    cv2.putText(frame, "WAKE UP!!! 😡", (50, 100),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

                    # 👁️ EYE SHAPE BORDER
                    draw_eye_shape(frame, landmarks, LEFT_EYE, w, h)
                    draw_eye_shape(frame, landmarks, RIGHT_EYE, w, h)

                    current_time = time.time()

                    # 🔊 AUDIO (MP3, no overlap + cooldown)
                    if not pygame.mixer.music.get_busy() and current_time - last_play_time > COOLDOWN:
                        pygame.mixer.music.play()
                        last_play_time = current_time
            else:
                sleep_start = None

    cv2.imshow("Sleep Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()