# ❤️ Heartbeat Monitor with Alert System

An Embedded Systems project that demonstrates real-time heartbeat monitoring concepts using BPM calculation, threshold-based alert generation, OLED display, LEDs, and a buzzer.

The project includes both a **Python-based heartbeat signal simulation** and an **Arduino UNO virtual hardware implementation using Wokwi**.

---

## 📌 Project Overview

The **Heartbeat Monitor with Alert System** is an educational embedded-systems prototype designed to demonstrate how a microcontroller can monitor a heartbeat-related signal, calculate or represent heart rate in Beats Per Minute (BPM), compare the value against configured thresholds, and generate an alert when the value is outside the configured range.

The system provides:

- BPM monitoring
- Heartbeat signal simulation
- Threshold-based classification
- OLED display
- Green LED for normal condition
- Red LED for alert condition
- Buzzer alert
- Serial Monitor output
- Python-based signal visualization
- Wokwi virtual hardware simulation

---

## ⚠️ Medical Disclaimer

**This project is an educational embedded-systems prototype and NOT a medical diagnostic device.**

The sensor readings and simulated values used in this project may be approximate and can be affected by noise, motion, sensor placement, and other factors.

The threshold values used in this project are **demonstration values only** and must not be considered medical recommendations or clinical diagnostic criteria.

This project must not be used to make medical decisions.

---

# 🎯 Objectives

The main objectives of this project are:

1. Understand heartbeat monitoring concepts.
2. Simulate heartbeat signals using Python.
3. Understand BPM calculation.
4. Demonstrate analog sensor input processing.
5. Interface an OLED display with Arduino.
6. Implement threshold-based decision logic.
7. Generate LED and buzzer alerts.
8. Test LOW, NORMAL, and HIGH BPM conditions.
9. Demonstrate an embedded system using virtual hardware.
10. Document the complete project as GitHub proof of work.

---

# ❓ Problem Statement

Continuous heart-rate monitoring is commonly used in wearable fitness devices, sports monitoring systems, rehabilitation systems, and patient-monitoring technologies.

However, developing a complete medical-grade monitoring device requires specialized hardware, sensors, signal processing, calibration, and validation.

This project focuses on the **embedded-systems learning aspect** by creating a low-cost educational prototype that demonstrates:

- Sensor input
- Signal processing
- BPM representation
- Decision making
- Display interfacing
- Alert generation

Since physical hardware was not available, the embedded system was validated using **Wokwi virtual hardware simulation**.

---

# 💡 How the System Works

The basic workflow is:

```text
Pulse Sensor / Simulated Input
            ↓
     Analog Signal
            ↓
       Arduino UNO
            ↓
    Signal Processing
            ↓
       BPM Value
            ↓
   Threshold Comparison
            ↓
     ┌──────┼──────┐
     ↓      ↓      ↓
    LOW   NORMAL   HIGH
     ↓      ↓      ↓
   RED    GREEN    RED
   LED     LED     LED
     ↓      ↓      ↓
  BUZZER   OFF    BUZZER
            ↓
        OLED Display
            ↓
       Serial Monitor


🏗️ System Architecture
Input
Pulse sensor concept
Simulated analog heartbeat input
Potentiometer used in Wokwi to represent different BPM values
Processing

Arduino UNO performs:

Analog input acquisition
BPM representation
Threshold comparison
Alert decision logic
Output control
Output
OLED display
Green LED
Red LED
Buzzer
Serial Monitor
🔧 Components Used
Hardware Design

The intended physical implementation uses:

Arduino UNO / ESP32
Pulse Sensor
OLED display
Green LED
Red LED
220Ω resistors
Buzzer
Breadboard
Jumper wires
Power supply
Virtual Implementation

Because physical hardware was unavailable, the project was implemented virtually using:

Arduino UNO
SSD1306 OLED
Potentiometer
Green LED
Red LED
Buzzer
Resistors
Wokwi simulation environment

The potentiometer is used as a controllable analog input representing simulated BPM levels.

🖥️ Software and Technologies
Arduino IDE
Arduino C / Embedded C
Wokwi
Python
NumPy
Matplotlib
Serial Monitor
Git / GitHub
🧠 Embedded Systems Concepts Used

This project demonstrates several important embedded-systems concepts.

Microcontroller

Arduino UNO acts as the main controller that receives input and controls the output devices.

GPIO

Digital GPIO pins are used to control:

Green LED
Red LED
Buzzer
ADC

Arduino's analog input A0 reads the simulated sensor signal.

I2C Communication

The OLED communicates with Arduino using I2C.

Arduino UNO:

A4 → SDA
A5 → SCL
Signal Processing

The Python simulation demonstrates the generation and visualization of heartbeat-like signals.

BPM Calculation

Heartbeat rate can be calculated using the time interval between consecutive detected beats.

Threshold Logic

The calculated or simulated BPM is compared with configured limits.

Serial Communication

Serial communication is used to monitor BPM and system status.

Alert Generation

The system activates visual and audio alerts when the BPM is outside the configured range.

🧮 BPM Calculation

The basic BPM formula is:

BPM = 60,000 / Time Between Two Beats (milliseconds)
Examples
Beat interval = 1000 ms

BPM = 60000 / 1000
    = 60 BPM
Beat interval = 750 ms

BPM = 60000 / 750
    = 80 BPM
Beat interval = 600 ms

BPM = 60000 / 600
    = 100 BPM
📊 Why Averaging Is Useful

Heartbeat signals may contain noise and false peaks.

For example:

Beat 1 → Beat 2 = 760 ms
Beat 2 → Beat 3 = 740 ms
Beat 3 → Beat 4 = 750 ms

Instead of using only one interval, multiple intervals can be averaged to obtain a more stable BPM estimate.

In a real embedded implementation, additional techniques could include:

Moving average
Low-pass filtering
Peak detection
Minimum peak distance
Signal normalization
🚨 Alert Logic

The project uses the following educational demonstration thresholds:

BPM < 60       → LOW
60 ≤ BPM ≤ 100 → NORMAL
BPM > 100      → HIGH
LOW Condition
BPM < 60

Output:

Red LED    → ON / blinking
Green LED  → OFF
Buzzer     → ON
OLED       → LOW
NORMAL Condition
60 ≤ BPM ≤ 100

Output:

Green LED  → ON
Red LED    → OFF
Buzzer     → OFF
OLED       → NORMAL
HIGH Condition
BPM > 100

Output:

Red LED    → ON / blinking
Green LED  → OFF
Buzzer     → ON
OLED       → HIGH

Important: These values are demonstration thresholds for the project and are not clinical heart-rate limits.

🔌 Circuit Connections
OLED SSD1306
OLED Pin	Arduino UNO
VCC	5V
GND	GND
SDA	A4
SCL	A5
Potentiometer / Simulated Input
Potentiometer	Arduino UNO
VCC	5V
GND	GND
SIG	A0

The potentiometer is used only for virtual simulation and represents different BPM levels.

Green LED
Arduino D8
    ↓
220Ω Resistor
    ↓
Green LED Anode (+)
Green LED Cathode (-)
    ↓
GND
Red LED
Arduino D9
    ↓
220Ω Resistor
    ↓
Red LED Anode (+)
Red LED Cathode (-)
    ↓
GND
Buzzer
Arduino D10
    ↓
Buzzer (+)

Buzzer (-)
    ↓
GND
🖼️ Circuit Architecture
                     ┌──────────────────┐
                     │  Potentiometer   │
                     │ Simulated Input  │
                     └────────┬─────────┘
                              │
                              │ A0
                              ↓
                     ┌──────────────────┐
                     │   Arduino UNO    │
                     │                  │
                     │ BPM Processing   │
                     │ Threshold Logic  │
                     └───────┬──────────┘
                             │
          ┌──────────────────┼──────────────────┐
          │                  │                  │
          ↓                  ↓                  ↓
     ┌─────────┐       ┌──────────┐       ┌─────────┐
     │  OLED   │       │   LEDs   │       │ Buzzer  │
     │ SSD1306 │       │ G / R    │       │         │
     └─────────┘       └──────────┘       └─────────┘
🐍 Python Heartbeat Simulation

A Python simulation is also included to generate a heartbeat-like waveform.

The simulation can:

Generate heartbeat peaks
Add random noise
Visualize the waveform
Simulate different BPM values
Demonstrate signal behavior before hardware implementation

Example conceptual workflow:

Target BPM
    ↓
Heartbeat Interval
    ↓
Generate Pulse Peaks
    ↓
Add Noise
    ↓
Plot Signal
📈 Python Signal Simulation

The Python simulation generates a synthetic waveform using:

NumPy
Gaussian-like heartbeat peaks
Random noise
Matplotlib visualization

Example:

Target BPM = 75

Duration = 10 seconds

Sampling Rate = 1000 Hz

The generated waveform can be used to understand the type of signal that a pulse sensor may produce.

🧪 Virtual Simulation
Why Wokwi?

Physical hardware was not available during development.

Therefore, Wokwi was used to validate the embedded control logic and peripheral interfaces.

Wokwi allows the following virtual components to be tested:

Arduino UNO
OLED
LEDs
Buzzer
Potentiometer
Serial Monitor
▶️ How to Run the Wokwi Simulation
Open the Wokwi Arduino simulator.
Create an Arduino UNO project.
Add:
SSD1306 OLED
Potentiometer
Green LED
Red LED
Buzzer
Make the connections according to the circuit table.
Install:
Adafruit SSD1306
Adafruit GFX
Copy the Arduino code into sketch.ino.
Start the simulation.
Adjust the potentiometer.
Observe the BPM on the OLED.
Observe the LEDs and buzzer.
Open Serial Monitor to observe system output.
🎛️ Simulation Testing

The potentiometer controls the simulated BPM.

The approximate mapping is:

Potentiometer Minimum
        ↓
      40 BPM
        ↓
      LOW
Potentiometer Middle
        ↓
    Approximately
     60–100 BPM
        ↓
     NORMAL
Potentiometer Maximum
        ↓
    Approximately
     100–140 BPM
        ↓
      HIGH
🧪 Test Cases
Test ID	Test Condition	Expected Result	Status
T01	System startup	OLED displays system ready	PASS
T02	BPM = 40	LOW alert	PASS
T03	BPM ≈ 80	NORMAL status	PASS
T04	BPM ≈ 120	HIGH alert	PASS
T05	Change potentiometer	BPM changes	PASS
T06	LOW condition	Red LED + buzzer	PASS
T07	NORMAL condition	Green LED, buzzer OFF	PASS
T08	HIGH condition	Red LED + buzzer	PASS
T09	OLED	BPM/status displayed	PASS
T10	Serial Monitor	BPM/status displayed	PASS
📺 Expected OLED Output
Normal
HEARTBEAT MONITOR

BPM: 80

STATUS: NORMAL

Green LED:

ON

Buzzer:

OFF
Low
HEARTBEAT MONITOR

BPM: 40

STATUS: LOW

Red LED:

BLINKING

Buzzer:

ON
High
HEARTBEAT MONITOR

BPM: 120

STATUS: HIGH

Red LED:

BLINKING

Buzzer:

ON
🖥️ Serial Monitor Example

Example normal condition:

BPM: 78 | STATUS: NORMAL
BPM: 80 | STATUS: NORMAL
BPM: 82 | STATUS: NORMAL

Example low condition:

BPM: 40 | STATUS: LOW | ALERT ON
BPM: 41 | STATUS: LOW | ALERT ON

Example high condition:

BPM: 120 | STATUS: HIGH | ALERT ON
BPM: 122 | STATUS: HIGH | ALERT ON
📁 Project Structure
Heartbeat-Monitor-Alert-Embedded-System/
│
├── src/
│
├── arduino_code/
│   └── heartbeat_monitor_wokwi.ino
│
├── simulation/
│   ├── heartbeat_simulation.py
│   └── ...
│
├── circuit_diagram/
│   └── wokwi_circuit.png
│
├── data/
│   └── ...
│
├── outputs/
│   └── ...
│
├── screenshots/
│   ├── 01_wokwi_complete_circuit.png
│   ├── 02_normal_bpm.png
│   ├── 03_low_bpm_alert.png
│   ├── 04_high_bpm_alert.png
│   └── 05_serial_monitor.png
│
├── reports/
│   └── test_results.md
│
├── docs/
│   └── ...
│
├── README.md
│
└── .gitignore
📂 Folder Description
src/

Contains supporting source files.

arduino_code/

Contains Arduino/Embedded C source code.

simulation/

Contains Python heartbeat signal simulation programs.

circuit_diagram/

Contains circuit diagrams and wiring images.

data/

Contains sample generated data.

outputs/

Contains generated graphs and output files.

screenshots/

Contains simulation evidence and testing screenshots.

reports/

Contains test results and project documentation.

docs/

Contains additional project documentation.

🧑‍💻 Arduino Code

The main Arduino implementation performs:

Analog input reading
BPM representation
Threshold comparison
OLED update
LED control
Buzzer control
Serial output

Main pins:

A0 → Simulated BPM input
A4 → OLED SDA
A5 → OLED SCL
D8 → Green LED
D9 → Red LED
D10 → Buzzer
🔬 Real Hardware Implementation

The intended real hardware version can use a pulse sensor instead of the Wokwi potentiometer.

Conceptually:

Pulse Sensor
     ↓
Arduino Analog Input
     ↓
Heartbeat Detection
     ↓
Beat-to-Beat Interval
     ↓
BPM Calculation
     ↓
Threshold Comparison
     ↓
OLED + LED + Buzzer

For a real implementation, additional signal-processing and calibration would be required.

🏭 Industry Relevance

Heartbeat monitoring concepts are used in:

Fitness trackers
Smart watches
Sports monitoring systems
Rehabilitation systems
Patient monitoring systems
Wearable healthcare technologies
Remote monitoring systems

Industry-oriented systems may use sensors such as optical PPG sensors and microcontrollers with more advanced filtering, wireless connectivity, data logging, and cloud integration.

This project demonstrates the foundational embedded concepts behind such systems.

📚 Learning Outcomes

Through this project, the following concepts were learned:

Embedded C programming
Arduino programming
Microcontroller architecture
GPIO
ADC
Analog signal acquisition
Sensor interfacing
BPM calculation
Threshold-based decision making
I2C communication
OLED interfacing
LED control
Buzzer control
Serial communication
Python signal simulation
Data visualization
Virtual hardware simulation
Embedded system testing
Technical documentation
⚠️ Limitations
Physical hardware was not available during development.
Wokwi was used for virtual hardware validation.
A potentiometer was used as a simulated BPM input.
The virtual input does not reproduce the complete characteristics of a real pulse sensor.
Real pulse sensors may produce noisy signals.
Motion artifacts can affect pulse detection.
Sensor placement can affect readings.
The prototype has not undergone medical validation.
Threshold values are only for educational demonstration.
The system must not be used for medical diagnosis.
🚀 Future Improvements

The project can be extended with:

Hardware
ESP32
MAX30102 optical sensor
Real pulse sensor
Rechargeable battery
Wearable enclosure
Software
Advanced peak detection
Moving average filtering
Digital filtering
Adaptive thresholds
Sensor fault detection
Connectivity
Bluetooth
Wi-Fi
Mobile application
Cloud dashboard
Remote monitoring
Data Analytics
Historical BPM graphs
CSV logging
Daily heart-rate trends
Real-time dashboard
Abnormal-event logging
🔐 Safety Considerations

This project is intended only for academic and educational purposes.

It does not replace professional medical equipment.

A real medical monitoring system would require:

Accurate sensors
Calibration
Medical-grade hardware
Signal validation
Electrical safety
Software verification
Clinical testing
Regulatory approval
📸 Project Evidence

The following screenshots are recommended as proof of work:

Complete Wokwi circuit
OLED startup screen
Normal BPM
Low BPM alert
High BPM alert
Green LED
Red LED
Buzzer
Serial Monitor
Python heartbeat waveform
Python generated graphs
Project folder structure
GitHub repository
README page

👨‍💻 Author

Kishor Kumar L

BE Computer Science and Engineering
Artificial Intelligence and Machine Learning