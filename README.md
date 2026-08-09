# 🚌 TRANS-IT

## AI-Powered Smart Bus Transportation System

> **Smarter Transportation. Intelligent Decisions. Better Journeys.**

TRANS-IT is an AI-powered smart transportation prototype that combines **Artificial Intelligence, Computer Vision, Machine Learning, IoT, Cloud Computing, and Mobile Application Development** to provide intelligent insights for public bus transportation.

The system is designed to process real-time passenger and crowd-related data and transform it into useful transportation information such as **bus occupancy, crowd levels, boarding probability, and estimated arrival information**.

---

## 📌 Project Overview

Public transportation users often face uncertainty regarding:

* How crowded a bus is
* Whether they can comfortably board a bus
* Which available bus is more suitable
* When a bus is expected to arrive
* How passenger conditions change in real time

TRANS-IT explores a technology-driven approach to address these challenges by combining **IoT-based sensing, computer vision, machine learning, and cloud-based data synchronization**.

The prototype consists of multiple components that collect, process, predict, and communicate transportation-related data.

---

# 🎯 Objectives

The major objectives of TRANS-IT are:

* To monitor passenger occupancy in real time.
* To detect and analyze crowd conditions using computer vision.
* To collect sensor data using ESP32-based embedded systems.
* To synchronize real-time data with Firebase.
* To apply machine learning for predictive transportation insights.
* To estimate boarding probability based on available information.
* To provide useful transportation information through a mobile application.
* To explore AI-assisted and multilingual travel assistance.

---

# 🚀 Key Features

### 👥 Real-Time Crowd Detection

Computer vision is used to detect people and estimate crowd levels from camera feeds.

### 🚌 Live Bus Occupancy Monitoring

ESP32 and IR sensors are used to collect passenger-related information from the bus.

### 📊 Intelligent Prediction

Machine learning models are used to process collected data and generate predictive insights.

### 🎯 Boarding Probability

The system estimates the possibility of passengers being able to board a particular bus based on available occupancy and crowd information.

### ⏱️ Arrival Information

The application presents estimated bus arrival information to help passengers make better travel decisions.

### 🤖 AI Travel Assistant

The planned mobile application includes a multilingual AI chatbot that can assist users with transportation-related queries.

### ☁️ Real-Time Cloud Synchronization

Firebase Realtime Database is used to synchronize data between the embedded system, backend components, and application layer.

---

# 🏗️ System Architecture

The overall system can be understood through the following pipeline:

```text
                  ┌─────────────────────┐
                  │     BUS / BUS STOP  │
                  └──────────┬──────────┘
                             │
                ┌────────────┴────────────┐
                │                         │
         ┌──────▼──────┐          ┌───────▼───────┐
         │ IR Sensors  │          │ Camera / CCTV │
         └──────┬──────┘          └───────┬───────┘
                │                         │
                │                         │
         ┌──────▼──────┐          ┌───────▼───────┐
         │    ESP32    │          │   YOLOv8      │
         │ Sensor Data │          │ Crowd Detection│
         └──────┬──────┘          └───────┬───────┘
                │                         │
                └────────────┬────────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ Firebase Realtime  │
                   │     Database       │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ AI / ML Processing │
                   │ & Prediction       │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ Transportation     │
                   │ Insights           │
                   └─────────┬──────────┘
                             │
                             ▼
                   ┌────────────────────┐
                   │ React Native App   │
                   │     TRANS-IT       │
                   └────────────────────┘
```

---

# 🧠 Artificial Intelligence & Computer Vision

## YOLOv8

TRANS-IT uses **YOLOv8** for computer vision-based person detection.

The model can be used to:

* Detect people in camera frames.
* Estimate the number of people present.
* Analyze crowd conditions.
* Generate real-time crowd-related information.

The trained/selected YOLO model used in the current prototype is:

```text
yolov8n.pt
```

---

# 🤖 Machine Learning

Machine learning models are used to transform collected transportation data into predictive information.

The current repository contains trained model files for:

```text
alighting_model.pkl
boarding_model.pkl
```

These models are used for prediction-related tasks within the prototype.

### Model Training

The machine learning workflow was developed and experimented with using:

**Google Colab**

The general workflow is:

```text
Data
  ↓
Data Preparation
  ↓
Feature Processing
  ↓
Model Training
  ↓
Model Evaluation
  ↓
Model Export
  ↓
Python Backend
  ↓
Prediction
```

---

# 📡 IoT & Embedded Systems

## ESP32

ESP32 is used as the primary embedded controller for the sensor-based component.

It provides:

* Sensor interfacing
* Data collection
* Network connectivity
* Communication with Firebase
* Real-time data transmission

## IR Sensors

IR sensors are integrated with the ESP32 to collect passenger-related events.

The sensor system provides the underlying data required for occupancy monitoring.

General flow:

```text
Passenger Event
      ↓
IR Sensor
      ↓
ESP32
      ↓
Data Processing
      ↓
Firebase Realtime Database
```

---

# ☁️ Firebase Integration

Firebase Realtime Database is used as the cloud-based data synchronization layer.

The ESP32 can communicate with Firebase to transmit real-time sensor information.

The overall communication flow is:

```text
ESP32
  ↓
Sensor Data
  ↓
Internet
  ↓
Firebase Realtime Database
  ↓
Backend / AI Pipeline
  ↓
Application
```

This allows different components of the system to access updated transportation information.

> **Security Note:** Firebase credentials and private configuration files are intentionally excluded from this repository.

---

# 📱 Mobile Application

The TRANS-IT mobile application is being developed using:

**React Native**

The application is designed to provide users with a simple interface for accessing transportation information.

Planned/implemented application capabilities include:

* Bus search
* Route information
* Live occupancy information
* Crowd-level information
* Arrival information
* Boarding probability
* Intelligent recommendations
* Multilingual AI chatbot

The React Native source code will be integrated into this repository as the application component is added.

---

# 🤖 Multilingual AI Chatbot

TRANS-IT also includes an AI-assisted chatbot concept designed to provide users with transportation-related assistance.

The chatbot is intended to support multilingual interaction and help users with queries related to:

* Routes
* Bus availability
* Crowd conditions
* Travel assistance
* Transportation information

The objective is to make the system more accessible to users who prefer interacting in regional languages.

---

# 🧩 Technology Stack

| Category                | Technology                 |
| ----------------------- | -------------------------- |
| Programming             | Python, C/C++              |
| Artificial Intelligence | Machine Learning           |
| Computer Vision         | YOLOv8                     |
| Model Training          | Google Colab               |
| Embedded System         | ESP32                      |
| Sensors                 | IR Sensors                 |
| Cloud                   | Firebase Realtime Database |
| Mobile Application      | React Native               |
| Database Communication  | Firebase                   |
| AI Assistant            | Multilingual AI Chatbot    |

---

# 📂 Repository Structure

The current repository contains the AI, machine learning, embedded, and Firebase-related components.

```text
TRANS-IT/
│
├── alighting_model.pkl
│
├── boarding_model.pkl
│
├── irex.ino
│
├── mainfunc.py
│
├── predictdup.py
│
├── re.json
│
├── yolov8n.pt
│
├── .gitignore
│
└── README.md
```

### File Description

| File                  | Purpose                                                     |
| --------------------- | ----------------------------------------------------------- |
| `alighting_model.pkl` | Trained model for alighting-related prediction              |
| `boarding_model.pkl`  | Trained model for boarding-related prediction               |
| `irex.ino`            | ESP32/embedded system code                                  |
| `mainfunc.py`         | Sanitized backend/main processing implementation            |
| `predictdup.py`       | Sanitized prediction implementation                         |
| `re.json`             | Supporting project configuration/data                       |
| `yolov8n.pt`          | YOLOv8 model weights                                        |
| `.gitignore`          | Prevents unwanted files and credentials from being uploaded |
| `README.md`           | Project documentation                                       |

---

# 🔄 Data Flow

The prototype follows a continuous data flow between the sensing, cloud, AI, and application components.

```text
       ┌─────────────┐
       │ IR Sensors  │
       └──────┬──────┘
              │
              ▼
       ┌─────────────┐
       │    ESP32    │
       └──────┬──────┘
              │
              ▼
     ┌──────────────────┐
     │ Firebase Realtime│
     │     Database     │
     └────────┬─────────┘
              │
              ▼
     ┌──────────────────┐
     │ Backend / Python │
     └────────┬─────────┘
              │
              ├─────────────────┐
              ▼                 ▼
       ┌─────────────┐    ┌──────────────┐
       │ ML Models   │    │   YOLOv8     │
       └──────┬──────┘    └──────┬───────┘
              │                  │
              └────────┬─────────┘
                       ▼
              ┌─────────────────┐
              │ Intelligent     │
              │ Insights        │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ React Native    │
              │ Application     │
              └─────────────────┘
```

---

# 🛠️ Installation & Setup

## Prerequisites

Before working with the project, install:

* Python 3.x
* Arduino IDE
* ESP32 board support
* Required Python packages
* Firebase project
* Google Colab for model training/experimentation

---

## Python Environment

Create a virtual environment if required:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies according to the Python modules used by the project.

---

# 🔐 Configuration

Sensitive configuration values are **not included in this repository**.

You will need to configure your own:

* Firebase project
* Firebase Realtime Database
* ESP32 Wi-Fi credentials
* Firebase authentication/configuration
* API credentials where applicable

Do **not** commit real passwords, private keys, API keys, or authentication credentials to GitHub.

---

# ▶️ Running the Project

The exact execution flow depends on the component being tested.

### AI / Prediction

The Python prediction components can be executed using Python:

```bash
python predictdup.py
```

### Embedded System

Open:

```text
irex.ino
```

using Arduino IDE.

Configure:

1. ESP32 board
2. Correct COM port
3. Wi-Fi credentials
4. Firebase configuration
5. Required libraries

Then upload the program to the ESP32.

---

# 📈 Expected System Workflow

```text
1. Sensors collect real-time events
             ↓
2. ESP32 processes sensor information
             ↓
3. ESP32 synchronizes data with Firebase
             ↓
4. Backend retrieves required information
             ↓
5. AI / ML models process the data
             ↓
6. Predictions and insights are generated
             ↓
7. Application displays relevant information
```

---

# 🔮 Future Enhancements

Future development can include:

* More comprehensive GPS-based bus tracking
* Improved arrival-time estimation
* Larger-scale passenger datasets
* More advanced crowd prediction
* Improved ML models
* Additional bus routes and locations
* Multilingual chatbot improvements
* Real-time notifications
* Smart bus-stop displays
* Larger-scale cloud deployment
* Improved mobile application analytics

---

# 📚 Learning Outcomes

This project provided hands-on experience in integrating multiple areas of computer science and engineering:

* Artificial Intelligence
* Computer Vision
* Machine Learning
* Embedded Systems
* IoT
* Cloud Computing
* Database Integration
* Mobile Application Development
* Real-Time Data Processing
* System Integration
* Team Collaboration
* Problem Solving

One of the major learning outcomes was understanding how **hardware, cloud infrastructure, AI models, and software applications can work together as a single system**.

---

# 👥 Team

## Team Byte and Bolt

* **PRASANNA S**
* **SUTHAKARAN A**
* **DHARINEESH N**
* **HELAN DONIKA S**
* **DHARSHINIKA S**

---

# 🎓 Institution

**Karpagam College of Engineering**

Coimbatore, Tamil Nadu, India.

---

# 📌 Project Status

### Current Prototype

The current repository contains the project's:

* AI/ML components
* YOLOv8 model
* ESP32 implementation
* IR sensor integration
* Firebase integration
* Prediction models

The React Native mobile application will be integrated into the same repository as a future component.

---

# ⚠️ Disclaimer

This repository represents an academic/prototype implementation developed for experimentation, learning, and demonstration purposes.

The system is not intended to replace official transportation infrastructure or safety-critical transportation systems without further testing, validation, and deployment-level engineering.

---

# ⭐ Acknowledgement

We would like to thank **Karpagam College of Engineering** for providing the opportunity, resources, and environment to explore this project and gain hands-on experience in AI, IoT, embedded systems, cloud technologies, and application development.

---

## 🚌 TRANS-IT

**AI • IoT • Computer Vision • Machine Learning • Cloud • Smart Transportation**

> **Building smarter transportation experiences through intelligent technology.**
