# Lio – Real-Time Touchless Desktop Assistant 🖐️🎙️

![Python Version](https://img.shields.io/badge/Python-3.10.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=google&logoColor=white)

**Lio** is an interactive multimodal desktop assistant enabling touchless system operation. By combining real-time computer vision, hand gesture recognition, and voice processing, Lio allows users to control system navigation, media, mouse events, and on-screen drawing without touching physical peripherals.

---

## 📸 Demo & Overview

Demo video coming soon.

---

## ✨ Key Features

### 🖐️ Gesture Control & Virtual Mouse

- **Cursor Movement:** Smooth cursor tracking using hand landmark coordinates.
- **Mouse Actions:** Click using custom hand pose.
- **Directional Controls:** Gesture-based scrolling up and down.
- **System Adjustments:** Gesture-based volume and screen brightness control.
- **Media & Shortcuts:** Screenshot capture and media play/pause.

### 🎨 Interactive Air Canvas

- **On-Screen Drawing:** Draw directly on the screen in real time using hand gestures.
- **Eraser:** Erase specific areas dynamically.
- **Canvas Management:** Clear the canvas using a dedicated gesture.

### 🎙️ Voice Automation Engine

- **Wake-Word Detection:** Continuously listens for the wake word **"Lio"**.
- **Website Navigation:** Open websites such as Spotify, YouTube, GitHub, LinkedIn, LeetCode, and Pinterest using voice commands.
- **Cursor Control:** Move the cursor using voice commands.
- **Mouse Actions:** Perform left click, double click, right click, drag, and release actions using voice.
- **Scrolling:** Start and stop scrolling using voice commands.
- **System Control:** Adjust volume and screen brightness through voice commands.
- **Media Control:** Control music playback through voice commands.

### ⚡ Concurrent Multithreading

- **Non-Blocking Execution:** Runs speech recognition in parallel with real-time MediaPipe visual processing to keep the main UI responsive.

---

## 🛠️ Tech Stack & Dependencies

- **Primary Language:** Python `3.10.11`
- **Computer Vision & Math:** `opencv-python`, `mediapipe`, `numpy`
- **System Automation:** `pyautogui`, `pycaw`, `screen-brightness-control`
- **Voice & Audio Processing:** `SpeechRecognition`, `PyAudio`, `pygame`
- **Concurrency:** `threading`

---

## 🚀 Setup & Installation

### Prerequisites

- Windows / macOS / Linux
- Python `3.10.11`
- Built-in or USB webcam
- Microphone

### Step 1: Clone the Repository

```bash
git clone https://github.com/alisha-khan6/lio-touchless-assistant.git
cd lio-touchless-assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install opencv-python mediapipe numpy pyautogui pycaw screen-brightness-control SpeechRecognition PyAudio pygame
```

---

## 🎵 Music Setup

Lio can play local music files from the `music/` directory.

Add your own `.mp3` files:

```text
music/
├── song1.mp3
├── song2.mp3
└── ...
```

---

## 🚀 Usage

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the required dependencies.
4. Add your own `.mp3` files to the `music/` folder.
5. Run the application:

```bash
python lio.py
```

6. Allow access to your webcam and microphone when prompted.

Lio will start real-time hand tracking and listen for voice commands using the wake word **"Lio"**.

---

## 🎙️ Voice Commands

Lio supports commands such as:

### 🌐 Website Navigation

- **"Lio, open Spotify"**
- **"Lio, open YouTube"**
- **"Lio, open GitHub"**
- **"Lio, open LinkedIn"**
- **"Lio, open LeetCode"**
- **"Lio, open Pinterest"**

### 🖱️ Cursor & Mouse

- **"Lio, move right"**
- **"Lio, move left"**
- **"Lio, move up"**
- **"Lio, move down"**
- **"Lio, click"**
- **"Lio, double click"**
- **"Lio, right click"**
- **"Lio, hold mouse"**
- **"Lio, release"**

### 📜 Scrolling

- **"Lio, scroll down"**
- **"Lio, scroll up"**
- **"Lio, stop scroll"**

### 🔊 System Controls

- **"Lio, increase the volume"**
- **"Lio, decrease the volume"**
- **"Lio, mute"**
- **"Lio, increase the brightness"**
- **"Lio, decrease the brightness"**

### 🎵 Media & Other Commands

- **"Lio, play music"**
- **"Lio, pause music"**
- **"Lio, screenshot"**

---

## 📁 Project Structure

```text
lio-touchless-assistant/
│
├── lio.py
├── README.md
├── .gitignore
└── music/
```

---

## 📌 Project Status

**Version:** 3.0

**Status:** Completed V1 Feature Set

Lio currently combines gesture-based computer vision with voice-controlled desktop automation for touchless computer interaction.

---

## 🔮 Future Improvements

- More natural-language voice commands
- Additional customizable gestures
- Improved voice recognition accuracy
- More desktop automation capabilities
- Cross-platform system control
- User-configurable gesture mappings

---


