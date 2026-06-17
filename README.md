# ✋ Iotelligent – Hand Gesture Recognition System using OpenCV & Arduino

Iotelligent is a real-time Computer Vision and IoT-based project that uses hand gesture recognition to control hardware through Arduino communication. The system detects hand landmarks using OpenCV and CVZone, processes finger gestures, and sends real-time gesture data to Arduino for touchless interaction.

This project demonstrates practical implementation of:
- Computer Vision
- Hand Tracking
- Human-Computer Interaction
- IoT & Arduino Integration
- Real-time Gesture Recognition

---

# 📌 Project Overview

Traditional hardware systems require physical interaction through switches, buttons, or remote devices. Iotelligent introduces a smart touchless control system powered by hand gestures.

The system:
- Detects hand landmarks in real-time
- Identifies finger positions
- Calculates finger distance
- Sends gesture data to Arduino
- Enables real-time gesture-based hardware interaction

This project combines AI-powered vision systems with IoT and embedded hardware communication.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Main Programming Language |
| OpenCV | Computer Vision |
| CVZone | Hand Tracking |
| NumPy | Numerical Operations |
| Arduino | Hardware Communication |
| PySerial | Serial Communication |
| MediaPipe | Hand Landmark Detection |

---

# 📂 Project Structure

```bash
Iotelligent/
│
├── Main.py
│
├── arduino/
│   └── arduino.ino
│
├── README.md
└── requirements.txt
```

---

# ⚙️ Project Workflow

## 1️⃣ Live Video Capture

The webcam captures real-time video feed using OpenCV.

```python
cap = cv2.VideoCapture(0)
```

---

## 2️⃣ Hand Detection & Tracking

The system detects and tracks hand landmarks using CVZone and MediaPipe.

```python
detector = HandDetector(detectionCon=0.8, maxHands=1)
```

Features:
- Hand landmark detection
- Finger tracking
- Real-time processing

---

## 3️⃣ Finger Gesture Detection

The project identifies:
- Which fingers are raised
- Finger positions
- Hand gesture patterns

```python
fingers1 = detector.fingersUp(hand1)
```

---

## 4️⃣ Distance-Based Gesture Control

The distance between thumb and index finger is calculated for dynamic gesture interaction.

```python
length, info, img = detector.findDistance(lmlist3, lmlist4, img)
```

---

## 5️⃣ Arduino Communication

Gesture data is transmitted to Arduino using serial communication.

```python
arduino.sendData(reslut)
```

This enables real-time hardware control using hand gestures.

---

# 📊 Features

- Real-time hand tracking
- Finger gesture recognition
- Arduino integration
- IoT-based interaction
- Distance-based gesture control
- Live webcam processing
- Touchless control system

---

# ▶️ How to Run the Project

## Clone the Repository

```bash
git clone https://github.com/your-username/Iotelligent.git
```

---

## Navigate to Project Folder

```bash
cd Iotelligent
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Upload Arduino Code

1. Open Arduino IDE
2. Navigate to:

```bash
arduino/arduino.ino
```

3. Upload the code to your Arduino board

---

## Update COM Port

Inside `Main.py`, update your Arduino COM port:

```python
arduino = SerialObject("COM5")
```

Replace `"COM5"` with your system COM port.

---

## Run the Python Program

```bash
python Main.py
```

Press:

```bash
q
```

to quit the application.

---

# 📈 Future Improvements

- Smart home automation
- Gesture-based robotic control
- Multi-hand tracking
- AI gesture classification
- Voice + gesture hybrid control
- IoT cloud integration
- Mobile app connectivity

---

# 🌟 Why This Project Matters

This project demonstrates:
- Real-time Computer Vision implementation
- AI + IoT integration
- Human-computer interaction systems
- Embedded hardware communication
- Gesture-based automation systems

Applications include:
- Smart homes
- Robotics
- Touchless interfaces
- Automation systems
- Assistive technology

---

# 👨‍💻 Author

### Jatin
Machine Learning, Computer Vision & IoT Enthusiast

If you found this project useful, feel free to ⭐ the repository.
