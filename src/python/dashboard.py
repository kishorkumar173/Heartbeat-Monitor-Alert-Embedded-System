# ============================================================
# HEARTBEAT MONITOR WITH ALERT SYSTEM
# Graphical Monitoring Dashboard
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

from heartbeat_signal import (
    generate_heartbeat_signal
)

from bpm_calculator import (
    moving_average_filter,
    detect_heartbeats,
    calculate_bpm
)

from alert_system import (
    get_alert_state,
    LOW_THRESHOLD,
    HIGH_THRESHOLD
)


# ============================================================
# CONFIGURATION
# ============================================================

SAMPLING_RATE = 1000

DURATION = 10

NOISE_LEVEL = 0.12

FILTER_WINDOW = 15

TARGET_BPM = 75


# ============================================================
# GENERATE HEARTBEAT SIGNAL
# ============================================================

time_axis, raw_signal = generate_heartbeat_signal(
    bpm=TARGET_BPM,
    duration=DURATION,
    sampling_rate=SAMPLING_RATE,
    noise_level=NOISE_LEVEL
)


# ============================================================
# FILTER SIGNAL
# ============================================================

filtered_signal = moving_average_filter(
    raw_signal,
    FILTER_WINDOW
)


# ============================================================
# DETECT HEARTBEATS
# ============================================================

peaks = detect_heartbeats(
    filtered_signal,
    SAMPLING_RATE
)


# ============================================================
# CALCULATE BPM
# ============================================================

calculated_bpm, intervals = calculate_bpm(
    peaks,
    SAMPLING_RATE
)


# ============================================================
# GET ALERT STATUS
# ============================================================

alert = get_alert_state(
    calculated_bpm
)


# ============================================================
# PRINT SYSTEM INFORMATION
# ============================================================

print("\n")
print("=" * 60)
print("        HEARTBEAT MONITOR DASHBOARD")
print("=" * 60)

print(
    f"\nTarget BPM       : {TARGET_BPM}"
)

print(
    f"Calculated BPM   : {calculated_bpm:.2f}"
)

print(
    f"Detected Beats   : {len(peaks)}"
)

print(
    f"Status           : {alert['status']}"
)

print(
    f"Green LED        : "
    f"{'ON' if alert['green_led'] else 'OFF'}"
)

print(
    f"Red LED          : "
    f"{'ON' if alert['red_led'] else 'OFF'}"
)

print(
    f"Buzzer           : "
    f"{'ON' if alert['buzzer'] else 'OFF'}"
)

print("=" * 60)


# ============================================================
# CREATE DASHBOARD
# ============================================================

fig = plt.figure(
    figsize=(14, 8)
)

fig.suptitle(
    "HEARTBEAT MONITOR WITH ALERT SYSTEM",
    fontsize=20
)


# ============================================================
# HEARTBEAT WAVEFORM
# ============================================================

ax1 = plt.subplot(2, 1, 1)

ax1.plot(
    time_axis,
    raw_signal,
    alpha=0.35,
    label="Raw Signal"
)

ax1.plot(
    time_axis,
    filtered_signal,
    label="Filtered Signal"
)

# Mark detected heartbeat peaks

ax1.plot(
    time_axis[peaks],
    filtered_signal[peaks],
    "x",
    markersize=10,
    label="Detected Beats"
)

ax1.set_title(
    "Heartbeat Signal"
)

ax1.set_xlabel(
    "Time (seconds)"
)

ax1.set_ylabel(
    "Signal Amplitude"
)

ax1.grid(True)

ax1.legend()


# ============================================================
# STATUS PANEL
# ============================================================

ax2 = plt.subplot(2, 1, 2)

ax2.axis("off")


# BPM text

ax2.text(
    0.50,
    0.72,
    f"{calculated_bpm:.1f} BPM",
    ha="center",
    va="center",
    fontsize=32
)


# Status text

ax2.text(
    0.50,
    0.50,
    f"STATUS: {alert['status']}",
    ha="center",
    va="center",
    fontsize=24
)


# LED information

ax2.text(
    0.25,
    0.25,
    f"GREEN LED\n"
    f"{'ON' if alert['green_led'] else 'OFF'}",
    ha="center",
    va="center",
    fontsize=18
)


ax2.text(
    0.50,
    0.25,
    f"RED LED\n"
    f"{'ON' if alert['red_led'] else 'OFF'}",
    ha="center",
    va="center",
    fontsize=18
)


ax2.text(
    0.75,
    0.25,
    f"BUZZER\n"
    f"{'ON' if alert['buzzer'] else 'OFF'}",
    ha="center",
    va="center",
    fontsize=18
)


# Threshold information

ax2.text(
    0.50,
    0.05,
    f"Educational Threshold: "
    f"{LOW_THRESHOLD} - {HIGH_THRESHOLD} BPM",
    ha="center",
    va="center",
    fontsize=12
)


plt.tight_layout()

plt.show()