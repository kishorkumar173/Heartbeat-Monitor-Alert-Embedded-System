import numpy as np
import matplotlib.pyplot as plt


def generate_heartbeat_signal(
    bpm=75,
    duration=10,
    sampling_rate=1000,
    noise_level=0.05
):
    """
    Generate a simulated heartbeat/pulse waveform.

    Parameters:
        bpm            : Target heart rate
        duration       : Signal duration in seconds
        sampling_rate  : Samples per second
        noise_level    : Amount of random noise

    Returns:
        time           : Time values
        signal         : Simulated heartbeat signal
    """

    # Create time axis
    time = np.arange(
        0,
        duration,
        1 / sampling_rate
    )

    # Time between two heartbeats
    beat_interval = 60 / bpm

    # Start with zero signal
    signal = np.zeros(len(time))

    # Generate heartbeat times
    beat_times = np.arange(
        0,
        duration,
        beat_interval
    )

    # Generate heartbeat peaks
    for beat_time in beat_times:

        # Position of heartbeat peak
        peak_position = int(
            beat_time * sampling_rate
        )

        # Width of heartbeat peak
        width = int(
            0.08 * sampling_rate
        )

        start = max(
            0,
            peak_position - width
        )

        end = min(
            len(signal),
            peak_position + width
        )

        # Sample positions
        x = np.arange(
            start,
            end
        )

        # Gaussian-like heartbeat peak
        peak = np.exp(
            -0.5
            * (
                (x - peak_position)
                / (width / 3)
            ) ** 2
        )

        signal[start:end] += peak

    # Generate random noise
    noise = np.random.normal(
        0,
        noise_level,
        len(signal)
    )

    # Add noise to heartbeat signal
    signal += noise

    return time, signal


def generate_no_pulse_signal(
    duration=10,
    sampling_rate=1000,
    noise_level=0.05
):
    """
    Generate a signal without heartbeat peaks.

    This is used to test the NO PULSE condition.
    """

    # Create time axis
    time = np.arange(
        0,
        duration,
        1 / sampling_rate
    )

    # Generate only random noise
    noise = np.random.normal(
        0,
        noise_level,
        len(time)
    )

    return time, noise


def plot_signal(
    time,
    signal,
    title="Simulated Heartbeat Signal"
):
    """
    Display the simulated heartbeat waveform.
    """

    plt.figure(figsize=(12, 5))

    plt.plot(
        time,
        signal
    )

    plt.title(title)

    plt.xlabel(
        "Time (seconds)"
    )

    plt.ylabel(
        "Signal Amplitude"
    )

    plt.grid(True)

    plt.tight_layout()

    plt.show()


if __name__ == "__main__":

    # ------------------------------------------------
    # TEST 1: NORMAL HEARTBEAT
    # ------------------------------------------------

    BPM = 75

    time, signal = generate_heartbeat_signal(
        bpm=BPM,
        duration=10,
        sampling_rate=1000,
        noise_level=0.05
    )

    plot_signal(
        time,
        signal,
        f"Simulated Heartbeat Signal - {BPM} BPM"
    )

    # ------------------------------------------------
    # TEST 2: NO PULSE
    # ------------------------------------------------

    time_no_pulse, signal_no_pulse = (
        generate_no_pulse_signal(
            duration=10,
            sampling_rate=1000,
            noise_level=0.05
        )
    )

    plot_signal(
        time_no_pulse,
        signal_no_pulse,
        "Simulated No-Pulse Signal"
    )