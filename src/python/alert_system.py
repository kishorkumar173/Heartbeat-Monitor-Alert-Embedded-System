# ============================================================
# HEARTBEAT MONITOR WITH ALERT SYSTEM
# Alert Logic Module
# ============================================================

LOW_THRESHOLD = 60
HIGH_THRESHOLD = 100


def get_heartbeat_status(bpm):
    """
    Determine the heartbeat status based on
    configured educational thresholds.

    Returns:
        LOW
        NORMAL
        HIGH
        NO PULSE
    """

    if bpm <= 0:
        return "NO PULSE"

    elif bpm < LOW_THRESHOLD:
        return "LOW"

    elif bpm > HIGH_THRESHOLD:
        return "HIGH"

    else:
        return "NORMAL"


def get_alert_state(bpm):
    """
    Determine LED and buzzer states.
    """

    status = get_heartbeat_status(bpm)

    if status == "NORMAL":

        return {
            "status": "NORMAL",
            "green_led": True,
            "red_led": False,
            "buzzer": False
        }

    elif status == "LOW":

        return {
            "status": "LOW",
            "green_led": False,
            "red_led": True,
            "buzzer": True
        }

    elif status == "HIGH":

        return {
            "status": "HIGH",
            "green_led": False,
            "red_led": True,
            "buzzer": True
        }

    else:

        return {
            "status": "NO PULSE",
            "green_led": False,
            "red_led": False,
            "buzzer": False
        }


def display_alert(bpm):
    """
    Print the heartbeat status and simulated
    hardware output.
    """

    alert = get_alert_state(bpm)

    print("\n" + "=" * 40)

    print("      HEARTBEAT ALERT SYSTEM")

    print("=" * 40)

    print(f"BPM          : {bpm:.2f}")

    print(f"STATUS       : {alert['status']}")

    print(
        f"GREEN LED    : "
        f"{'ON' if alert['green_led'] else 'OFF'}"
    )

    print(
        f"RED LED      : "
        f"{'ON' if alert['red_led'] else 'OFF'}"
    )

    print(
        f"BUZZER       : "
        f"{'ON' if alert['buzzer'] else 'OFF'}"
    )

    print("=" * 40)


if __name__ == "__main__":

    print("\nTesting Heartbeat Alert System")

    test_values = [
        0,
        50,
        59,
        60,
        75,
        100,
        101,
        120
    ]

    for bpm in test_values:

        display_alert(bpm)