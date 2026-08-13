#ifndef PULSE_PROCESSING_H
#define PULSE_PROCESSING_H

#include <Arduino.h>

// ------------------------------------------------------------
// Configuration
// ------------------------------------------------------------

#define MAX_BEAT_INTERVALS 5

// ------------------------------------------------------------
// Pulse Processing Class
// ------------------------------------------------------------

class PulseProcessor {

private:

    unsigned long lastBeatTime;

    float beatIntervals[MAX_BEAT_INTERVALS];

    int intervalIndex;

    int intervalCount;

    bool beatDetected;

public:

    PulseProcessor();

    bool detectBeat(
        int signalValue,
        unsigned long currentTime
    );

    float calculateBPM();

    void reset();

    bool hasValidBPM();

};

#endif