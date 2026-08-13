# ============================================================
# HEARTBEAT MONITOR WITH ALERT SYSTEM
# Continuous Simulation + No-Pulse Detection + Data Logging
# ============================================================

import csv
import os
import time
from datetime import datetime

from heartbeat_signal import (
    generate_heartbeat_signal,
    generate_no_pulse_signal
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

SIGNAL_DURATION = 10

NOISE_LEVEL = 0.12

FILTER_WINDOW = 15

OUTPUT_DIRECTORY = "data"

CSV_FILE = os.path.join(
    OUTPUT_DIRECTORY,
    "heartbeat_readings.csv"
)


# ============================================================
# CREATE DATA DIRECTORY
# ============================================================

os.makedirs(
    OUTPUT_DIRECTORY,
    exist_ok=True
)


# ============================================================
# INITIALIZE CSV
# ============================================================

def initialize_csv():

    with open(
        CSV_FILE,
        mode="w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Target_BPM",
            "Calculated_BPM",
            "Status",
            "Green_LED",
            "Red_LED",
            "Buzzer"
        ])


# ============================================================
# PROCESS HEARTBEAT SIGNAL
# ============================================================

def process_signal(signal):

    # Filter signal

    filtered_signal = moving_average_filter(
        signal,
        FILTER_WINDOW
    )

    # Detect peaks

    peaks = detect_heartbeats(
        filtered_signal,
        SAMPLING_RATE
    )

    # Calculate BPM

    bpm, intervals = calculate_bpm(
        peaks,
        SAMPLING_RATE
    )

    return bpm, len(peaks)


# ============================================================
# GENERATE SIMULATED READING
# ============================================================

def generate_reading(target_bpm):

    # NO PULSE condition

    if target_bpm == 0:

        time_axis, signal = (
            generate_no_pulse_signal(
                duration=SIGNAL_DURATION,
                sampling_rate=SAMPLING_RATE,
                noise_level=NOISE_LEVEL
            )
        )

    else:

        time_axis, signal = (
            generate_heartbeat_signal(
                bpm=target_bpm,
                duration=SIGNAL_DURATION,
                sampling_rate=SAMPLING_RATE,
                noise_level=NOISE_LEVEL
            )
        )

    # Process signal

    calculated_bpm, detected_beats = (
        process_signal(signal)
    )

    return (
        calculated_bpm,
        detected_beats
    )


# ============================================================
# SAVE DATA
# ============================================================

def save_reading(
    target_bpm,
    calculated_bpm,
    alert
):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        CSV_FILE,
        mode="a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            timestamp,
            target_bpm,
            round(calculated_bpm, 2),
            alert["status"],
            alert["green_led"],
            alert["red_led"],
            alert["buzzer"]
        ])


# ============================================================
# DISPLAY RESULT
# ============================================================

def display_reading(
    target_bpm,
    calculated_bpm,
    detected_beats,
    alert
):

    print("\n" + "=" * 60)

    print(
        "          HEARTBEAT MONITOR"
    )

    print("=" * 60)

    if target_bpm == 0:

        print(
            "Sensor Condition     : NO PULSE"
        )

    else:

        print(
            f"Target Simulated BPM : "
            f"{target_bpm}"
        )

    print(
        f"Detected Beats       : "
        f"{detected_beats}"
    )

    print(
        f"Calculated BPM       : "
        f"{calculated_bpm:.2f}"
    )

    print(
        f"Status               : "
        f"{alert['status']}"
    )

    print(
        f"Green LED            : "
        f"{'ON' if alert['green_led'] else 'OFF'}"
    )

    print(
        f"Red LED              : "
        f"{'ON' if alert['red_led'] else 'OFF'}"
    )

    print(
        f"Buzzer               : "
        f"{'ON' if alert['buzzer'] else 'OFF'}"
    )

    print(
        f"Threshold Range      : "
        f"{LOW_THRESHOLD} - {HIGH_THRESHOLD} BPM"
    )

    print("=" * 60)


# ============================================================
# MAIN
# ============================================================

def main():

    print("\n")
    print("=" * 60)
    print(
        "   HEARTBEAT MONITOR WITH ALERT SYSTEM"
    )
    print("=" * 60)

    print(
        "\nEducational prototype."
    )

    print(
        "NOT a medical diagnostic device."
    )

    initialize_csv()

    # --------------------------------------------------------
    # SIMULATION SEQUENCE
    # --------------------------------------------------------

    simulation_sequence = [
        72,     # Normal
        75,     # Normal
        80,     # Normal
        105,    # High
        110,    # High
        78,     # Normal
        55,     # Low
        50,     # Low
        70,     # Normal
        0       # No pulse
    ]

    print(
        "\nStarting continuous monitoring simulation..."
    )

    for target_bpm in simulation_sequence:

        calculated_bpm, detected_beats = (
            generate_reading(
                target_bpm
            )
        )

        alert = get_alert_state(
            calculated_bpm
        )

        display_reading(
            target_bpm,
            calculated_bpm,
            detected_beats,
            alert
        )

        save_reading(
            target_bpm,
            calculated_bpm,
            alert
        )

        time.sleep(1)

    print("\n")
    print("=" * 60)

    print(
        "Monitoring simulation completed."
    )

    print(
        f"Data saved to: {CSV_FILE}"
    )

    print("=" * 60)


if __name__ == "__main__":

    main()