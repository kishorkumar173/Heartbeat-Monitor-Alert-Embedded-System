// ============================================================
// HEARTBEAT MONITOR WITH ALERT SYSTEM
// Arduino + Pulse Sensor + OLED + LED + Buzzer
// ============================================================
//
// Educational prototype only.
// NOT a medical diagnostic device.
//
// ============================================================

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#include "pulse_processing.h"


// ============================================================
// OLED CONFIGURATION
// ============================================================

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

#define OLED_RESET -1

#define OLED_ADDRESS 0x3C


Adafruit_SSD1306 display(
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    &Wire,
    OLED_RESET
);


// ============================================================
// PIN CONFIGURATION
// ============================================================

const int PULSE_SENSOR_PIN = A0;

const int GREEN_LED_PIN = 8;

const int RED_LED_PIN = 9;

const int BUZZER_PIN = 10;


// ============================================================
// BPM THRESHOLDS
// ============================================================

const float LOW_BPM_THRESHOLD = 60.0;

const float HIGH_BPM_THRESHOLD = 100.0;


// ============================================================
// PULSE PROCESSOR
// ============================================================

PulseProcessor pulseProcessor;


// ============================================================
// VARIABLES
// ============================================================

unsigned long lastDisplayTime = 0;

const unsigned long DISPLAY_INTERVAL = 1000;

float currentBPM = 0;


// ============================================================
// DISPLAY STARTUP
// ============================================================

void showStartupScreen()
{
    display.clearDisplay();

    display.setTextColor(SSD1306_WHITE);

    display.setTextSize(1);

    display.setCursor(10, 5);

    display.println(
        "HEARTBEAT MONITOR"
    );

    display.setCursor(20, 25);

    display.println(
        "Embedded System"
    );

    display.setCursor(10, 45);

    display.println(
        "Educational Prototype"
    );

    display.display();

    delay(2000);
}


// ============================================================
// UPDATE OLED
// ============================================================

void updateDisplay(
    float bpm,
    const char* status
)
{
    display.clearDisplay();

    display.setTextColor(
        SSD1306_WHITE
    );


    // --------------------------------------------------------
    // Title
    // --------------------------------------------------------

    display.setTextSize(1);

    display.setCursor(0, 0);

    display.println(
        "HEARTBEAT MONITOR"
    );


    // --------------------------------------------------------
    // BPM
    // --------------------------------------------------------

    display.setTextSize(2);

    display.setCursor(0, 18);

    display.print(
        "BPM:"
    );

    display.print(
        bpm,
        1
    );


    // --------------------------------------------------------
    // Status
    // --------------------------------------------------------

    display.setTextSize(1);

    display.setCursor(0, 45);

    display.print(
        "STATUS: "
    );

    display.println(
        status
    );


    display.display();
}


// ============================================================
// SETUP
// ============================================================

void setup()
{
    Serial.begin(9600);


    // --------------------------------------------------------
    // Pin configuration
    // --------------------------------------------------------

    pinMode(
        PULSE_SENSOR_PIN,
        INPUT
    );

    pinMode(
        GREEN_LED_PIN,
        OUTPUT
    );

    pinMode(
        RED_LED_PIN,
        OUTPUT
    );

    pinMode(
        BUZZER_PIN,
        OUTPUT
    );


    // --------------------------------------------------------
    // Initial output state
    // --------------------------------------------------------

    digitalWrite(
        GREEN_LED_PIN,
        LOW
    );

    digitalWrite(
        RED_LED_PIN,
        LOW
    );

    digitalWrite(
        BUZZER_PIN,
        LOW
    );


    // --------------------------------------------------------
    // Initialize OLED
    // --------------------------------------------------------

    if (
        !display.begin(
            SSD1306_SWITCHCAPVCC,
            OLED_ADDRESS
        )
    )
    {
        Serial.println(
            "OLED initialization failed!"
        );

        while (true)
        {
            // Stop execution
        }
    }


    // --------------------------------------------------------
    // Startup OLED
    // --------------------------------------------------------

    showStartupScreen();


    // --------------------------------------------------------
    // Serial startup information
    // --------------------------------------------------------

    Serial.println(
        "======================================"
    );

    Serial.println(
        " HEARTBEAT MONITOR"
    );

    Serial.println(
        " Arduino Embedded System"
    );

    Serial.println(
        "======================================"
    );

    Serial.println(
        "Educational prototype only."
    );

    Serial.println(
        "Not a medical diagnostic device."
    );

    Serial.println();
}


// ============================================================
// MAIN LOOP
// ============================================================

void loop()
{
    // --------------------------------------------------------
    // Read pulse sensor
    // --------------------------------------------------------

    int sensorValue =
        analogRead(
            PULSE_SENSOR_PIN
        );


    // --------------------------------------------------------
    // Get current time
    // --------------------------------------------------------

    unsigned long currentTime =
        millis();


    // --------------------------------------------------------
    // Detect heartbeat
    // --------------------------------------------------------

    pulseProcessor.detectBeat(
        sensorValue,
        currentTime
    );


    // --------------------------------------------------------
    // Calculate BPM
    // --------------------------------------------------------

    if (
        pulseProcessor.hasValidBPM()
    )
    {
        currentBPM =
            pulseProcessor.calculateBPM();
    }


    // --------------------------------------------------------
    // Update display every second
    // --------------------------------------------------------

    if (
        currentTime -
        lastDisplayTime >=
        DISPLAY_INTERVAL
    )
    {
        lastDisplayTime =
            currentTime;


        // ====================================================
        // NO PULSE
        // ====================================================

        if (currentBPM <= 0)
        {
            Serial.println(
                "STATUS: NO PULSE"
            );


            digitalWrite(
                GREEN_LED_PIN,
                LOW
            );

            digitalWrite(
                RED_LED_PIN,
                LOW
            );

            digitalWrite(
                BUZZER_PIN,
                LOW
            );


            updateDisplay(
                0,
                "NO PULSE"
            );
        }


        // ====================================================
        // LOW BPM
        // ====================================================

        else if (
            currentBPM <
            LOW_BPM_THRESHOLD
        )
        {
            Serial.print(
                "BPM: "
            );

            Serial.print(
                currentBPM
            );

            Serial.println(
                " | STATUS: LOW"
            );


            digitalWrite(
                GREEN_LED_PIN,
                LOW
            );

            digitalWrite(
                RED_LED_PIN,
                HIGH
            );

            digitalWrite(
                BUZZER_PIN,
                HIGH
            );


            updateDisplay(
                currentBPM,
                "LOW"
            );
        }


        // ====================================================
        // HIGH BPM
        // ====================================================

        else if (
            currentBPM >
            HIGH_BPM_THRESHOLD
        )
        {
            Serial.print(
                "BPM: "
            );

            Serial.print(
                currentBPM
            );

            Serial.println(
                " | STATUS: HIGH"
            );


            digitalWrite(
                GREEN_LED_PIN,
                LOW
            );

            digitalWrite(
                RED_LED_PIN,
                HIGH
            );

            digitalWrite(
                BUZZER_PIN,
                HIGH
            );


            updateDisplay(
                currentBPM,
                "HIGH"
            );
        }


        // ====================================================
        // NORMAL BPM
        // ====================================================

        else
        {
            Serial.print(
                "BPM: "
            );

            Serial.print(
                currentBPM
            );

            Serial.println(
                " | STATUS: NORMAL"
            );


            digitalWrite(
                GREEN_LED_PIN,
                HIGH
            );

            digitalWrite(
                RED_LED_PIN,
                LOW
            );

            digitalWrite(
                BUZZER_PIN,
                LOW
            );


            updateDisplay(
                currentBPM,
                "NORMAL"
            );
        }
    }


    // --------------------------------------------------------
    // Sampling delay
    // --------------------------------------------------------

    delay(10);
}