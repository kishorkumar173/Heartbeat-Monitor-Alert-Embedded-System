# Heartbeat Monitor - Test Results

## Test Environment

Simulation Platform: Wokwi
Microcontroller: Arduino UNO
Display: SSD1306 OLED
Input: Potentiometer-based simulated BPM
Alert Output: Red LED and Buzzer
Normal Indicator: Green LED

> This project is an educational embedded-systems prototype.
> It is not a medical diagnostic device.

---

## Test Cases

| Test ID | Condition | BPM | Expected Result | Status |
|--------|-----------|-----|-----------------|--------|
| T01 | System startup | -- | OLED shows SYSTEM READY | PASS |
| T02 | Low BPM | 40 | LOW + Red LED + Buzzer | PASS |
| T03 | Normal BPM | 80 | NORMAL + Green LED | PASS |
| T04 | High BPM | 120 | HIGH + Red LED + Buzzer | PASS |
| T05 | BPM adjustment | Variable | OLED BPM changes | PASS |
| T06 | Serial monitoring | Variable | BPM/status printed | PASS |
| T07 | OLED display | Variable | BPM/status displayed | PASS |
| T08 | Alert reset | Normal | Red LED/Buzzer OFF | PASS |

---

## Observed Results

### Low BPM

BPM below the configured educational threshold produced:

- LOW status
- Red LED alert
- Buzzer alert
- OLED status update

### Normal BPM

BPM inside the configured demonstration range produced:

- NORMAL status
- Green LED ON
- Red LED OFF
- Buzzer OFF

### High BPM

BPM above the configured educational threshold produced:

- HIGH status
- Red LED alert
- Buzzer alert
- OLED status update

---

## Conclusion

All major embedded functions were successfully demonstrated
using virtual simulation.

The system successfully demonstrated:

- Analog input acquisition
- BPM representation
- Threshold comparison
- OLED display
- LED indication
- Buzzer alert
- Serial monitoring