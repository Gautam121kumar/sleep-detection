# 😴 AI Sleep Detection & Alert System

This is a Python-based application that uses **Computer Vision (MediaPipe + OpenCV)** to detect eye closure in a live webcam feed. When the system detects that your eyes are closed for too long, it triggers an audio alert.

This tool is useful for **late-night study sessions, coding marathons, or preventing drowsiness while working**.

---

## 🚀 Features

- 👁️ Real-time Eye Detection using MediaPipe Face Mesh  
- ⚠️ Drowsiness Detection based on eye closure duration  
- 🔊 Audio Alert when sleep is detected  
- 🎯 Visual Feedback (eye highlight + warning text)  
- 🔁 Cooldown System to prevent repeated alerts  
- ⚡ Lightweight & runs on normal laptops  

---

## 🛠️ Prerequisites

- Python 3.8 or higher  
- Webcam  

---

## 📦 Installation

1. Clone or download this repository

2. Open terminal/command prompt in the project folder

3. Install required libraries:

```bash
pip install opencv-python mediapipe pygame numpy

python app.py