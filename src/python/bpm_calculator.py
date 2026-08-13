import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

from heartbeat_signal import generate_heartbeat_signal


def moving_average_filter(signal, window_size=15):
    """
    Reduce high-frequency noise using a moving average filter.
    """

    if window_size < 1:
        return signal

    kernel = np.ones(window_size) / window_size

    filtered_signal = np.convolve(
        signal,
        kernel,
        mode="same"
    )

    return filtered_signal


def detect_heartbeats(signal, sampling_rate=1000):
    """
    Detect heartbeat peaks from the filtered signal.
    """

    minimum_distance = int(0.3 * sampling_rate)

    peaks, _ = find_peaks(
        signal,
        distance=minimum_distance,
        prominence=0.15
    )

    return peaks


def calculate_bpm(peaks, sampling_rate=1000):
    """
    Calculate BPM using the average interval
    between detected heartbeat peaks.
    """

    if len(peaks) < 2:
        return 0, []

    peak_times = peaks / sampling_rate

    intervals = np.diff(peak_times)

    intervals_ms = intervals * 1000

    average_interval_ms = np.mean(intervals_ms)

    bpm = 60000 / average_interval_ms

    return bpm, intervals_ms


def smooth_bpm(bpm_values, window_size=5):
    """
    Smooth BPM values using a moving average.
    """

    if len(bpm_values) == 0:
        return 0

    window = min(window_size, len(bpm_values))

    return np.mean(bpm_values[-window:])


def plot_comparison(
    time,
    raw_signal,
    filtered_signal,
    peaks,
    bpm
):
    """
    Display raw signal and filtered signal.
    """

    plt.figure(figsize=(12, 6))

    plt.plot(
        time,
        raw_signal,
        alpha=0.4,
        label="Raw Signal"
    )

    plt.plot(
        time,
        filtered_signal,
        label="Filtered Signal"
    )

    plt.plot(
        time[peaks],
        filtered_signal[peaks],
        "x",
        markersize=10,
        label="Detected Beats"
    )

    plt.title(
        f"Filtered Heartbeat Signal - BPM: {bpm:.2f}"
    )

    plt.xlabel("Time (seconds)")
    plt.ylabel("Signal Amplitude")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":

    # ------------------------------------------------
    # CONFIGURATION
    # ------------------------------------------------

    TARGET_BPM = 75

    SAMPLING_RATE = 1000

    DURATION = 10

    NOISE_LEVEL = 0.12

    FILTER_WINDOW = 15

    # ------------------------------------------------
    # GENERATE RAW HEARTBEAT
    # ------------------------------------------------

    time, raw_signal = generate_heartbeat_signal(
        bpm=TARGET_BPM,
        duration=DURATION,
        sampling_rate=SAMPLING_RATE,
        noise_level=NOISE_LEVEL
    )

    # ------------------------------------------------
    # FILTER SIGNAL
    # ------------------------------------------------

    filtered_signal = moving_average_filter(
        raw_signal,
        FILTER_WINDOW
    )

    # ------------------------------------------------
    # DETECT HEARTBEATS
    # ------------------------------------------------

    peaks = detect_heartbeats(
        filtered_signal,
        SAMPLING_RATE
    )

    # ------------------------------------------------
    # CALCULATE BPM
    # ------------------------------------------------

    calculated_bpm, intervals = calculate_bpm(
        peaks,
        SAMPLING_RATE
    )

    # ------------------------------------------------
    # OUTPUT
    # ------------------------------------------------

    print("\n" + "=" * 50)
    print("     HEARTBEAT SIGNAL PROCESSING")
    print("=" * 50)

    print(f"\nTarget BPM          : {TARGET_BPM}")
    print(f"Noise Level         : {NOISE_LEVEL}")
    print(f"Filter Window       : {FILTER_WINDOW}")
    print(f"Detected Beats      : {len(peaks)}")

    if len(intervals) > 0:

        print("\nBeat Intervals:")

        for i, interval in enumerate(
            intervals,
            start=1
        ):
            print(
                f"Beat {i:02d}: "
                f"{interval:.2f} ms"
            )

        print(
            f"\nAverage Interval    : "
            f"{np.mean(intervals):.2f} ms"
        )

        print(
            f"Calculated BPM      : "
            f"{calculated_bpm:.2f}"
        )

    else:

        print("\nNot enough beats detected.")

    print("=" * 50)

    # ------------------------------------------------
    # PLOT
    # ------------------------------------------------

    plot_comparison(
        time,
        raw_signal,
        filtered_signal,
        peaks,
        calculated_bpm
    )