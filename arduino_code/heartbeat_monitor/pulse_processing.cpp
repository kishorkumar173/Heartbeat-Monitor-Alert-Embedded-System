#include "pulse_processing.h"


// ============================================================
// Constructor
// ============================================================

PulseProcessor::PulseProcessor()
{
    reset();
}


// ============================================================
// Reset Processor
// ============================================================

void PulseProcessor::reset()
{
    lastBeatTime = 0;

    intervalIndex = 0;

    intervalCount = 0;

    beatDetected = false;

    for (int i = 0; i < MAX_BEAT_INTERVALS; i++)
    {
        beatIntervals[i] = 0;
    }
}


// ============================================================
// Heartbeat Detection
// ============================================================

bool PulseProcessor::detectBeat(
    int signalValue,
    unsigned long currentTime
)
{
    /*
       Basic threshold-based heartbeat detection.

       This is an educational implementation.

       A real medical-grade system would require
       significantly more sophisticated signal processing.
    */

    const int threshold = 550;

    static bool aboveThreshold = false;


    // Signal crossed threshold

    if (
        signalValue > threshold &&
        !aboveThreshold
    )
    {
        aboveThreshold = true;

        beatDetected = true;


        // If this is not the first beat

        if (lastBeatTime > 0)
        {
            unsigned long interval =
                currentTime - lastBeatTime;


            // Accept physiologically reasonable
            // demonstration intervals

            if (
                interval >= 300 &&
                interval <= 2000
            )
            {
                beatIntervals[
                    intervalIndex
                ] = interval;

                intervalIndex++;

                if (
                    intervalIndex >=
                    MAX_BEAT_INTERVALS
                )
                {
                    intervalIndex = 0;
                }

                if (
                    intervalCount <
                    MAX_BEAT_INTERVALS
                )
                {
                    intervalCount++;
                }
            }
        }


        lastBeatTime = currentTime;

        return true;
    }


    // Signal went below threshold

    if (
        signalValue < threshold - 20
    )
    {
        aboveThreshold = false;
    }


    beatDetected = false;

    return false;
}


// ============================================================
// Calculate BPM
// ============================================================

float PulseProcessor::calculateBPM()
{
    if (intervalCount == 0)
    {
        return 0;
    }


    float totalInterval = 0;


    for (
        int i = 0;
        i < intervalCount;
        i++
    )
    {
        totalInterval +=
            beatIntervals[i];
    }


    float averageInterval =
        totalInterval /
        intervalCount;


    if (averageInterval <= 0)
    {
        return 0;
    }


    float bpm =
        60000.0 /
        averageInterval;


    return bpm;
}


// ============================================================
// Check BPM Availability
// ============================================================

bool PulseProcessor::hasValidBPM()
{
    return intervalCount > 0;
}