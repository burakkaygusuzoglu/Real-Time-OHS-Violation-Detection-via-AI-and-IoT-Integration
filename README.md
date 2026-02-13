\# 🛡️ AI-Powered Real-Time OHS Violation Detection \& IoT Alert System



!\[Python](https://img.shields.io/badge/Python-3.8+-blue.svg)

!\[YOLO11](https://img.shields.io/badge/YOLO-v11-orange.svg)

!\[ESP32](https://img.shields.io/badge/Hardware-ESP32-red.svg)

!\[OpenCV](https://img.shields.io/badge/Library-OpenCV-green.svg)



An end-to-end Computer Vision and IoT solution engineered to monitor Occupational Health and Safety (OHS) compliance in real-time. The system detects missing safety gear (helmets and vests), triggers physical alarms on-site via an ESP32, and sends photographic evidence to management through Telegram.



\## 🚀 Project Overview

Workplace safety requires immediate action. This system replaces manual monitoring with an automated pipeline. Using a custom-trained \*\*YOLO11\*\* object detection model, the software continuously analyzes camera feeds. Upon verifying a safety violation (e.g., a worker without a helmet), it bridges the gap between software and hardware by commanding an \*\*ESP32\*\* to sound a physical alarm, while simultaneously logging the event via a Telegram bot.



\## ✨ Key Technical Features

\- \*\*Custom Object Detection:\*\* YOLO11 model trained for \*\*40 epochs\*\* on a custom dataset tailored for 4 specific classes: `Helmet`, `No Helmet`, `Vest`, `No Vest`.

\- \*\*Hardware Integration (IoT):\*\* Real-time serial communication with an ESP32 microcontroller to trigger physical relays (sirens/warning lights).

\- \*\*Smart Verification Algorithm:\*\* Implemented a frame-buffer and "patience limit" logic to filter out temporary occlusions and eliminate false positive alarms.

\- \*\*Automated Reporting:\*\* Instantaneous Telegram notifications including the exact timestamp, violation type, and the captured image frame.

\- \*\*Optimized Model Training:\*\* Successfully mitigated initial overfitting issues through strategic dataset balancing, label refinement, and hyperparameter tuning.



\## 🧠 System Architecture

1\. \*\*Input:\*\* Live video feed via Webcam/RTSP.

2\. \*\*Processing:\*\* Python script runs inference using YOLO11.

3\. \*\*Logic:\*\* Verification algorithm checks if the violation persists beyond the "patience threshold".

4\. \*\*Action (Digital):\*\* Saves the annotated frame and dispatches it via Telegram Bot API.

5\. \*\*Action (Physical):\*\* Sends a serial signal to the ESP32 to trigger the physical alarm circuit.



\## 📊 Model Training \& Performance

\- \*\*Epochs:\*\* 40

\- \*\*Framework:\*\* Ultralytics YOLO11

\- \*\*Optimization:\*\* Addressed data imbalance to improve the generalization of the model, resulting in highly stable validation loss curves and a robust mAP (Mean Average Precision) score by the 40th epoch. 

\*(Note: Add your results.png graph here to visually prove the model's success)\*



\## 🛠️ Tech Stack

\- \*\*Machine Learning / Vision:\*\* Python, Ultralytics (YOLO11), OpenCV, PyTorch

\- \*\*Embedded / Hardware:\*\* C++ (Arduino IDE), ESP32 Development Board, Serial Communication

\- \*\*APIs \& Tools:\*\* Telegram Bot API, Git



---

\*Developed by Burak Kaygusuzoğlu and Kutay Eter\*

