// Raw LD2460 frame stream on stdout, for the emulated board's radar UART.
// Same simulator as the native build (radar_sim.cpp, same SIM_* variables), but the
// bytes go to stdout instead of to the sketch. Fault notices still go to stderr.
#include "Arduino.h"

int main() {
    // Unbuffered: each byte leaves at once (a few hundred bytes per second at most)
    std::setvbuf(stdout, nullptr, _IONBF, 0);
    HardwareSerial radar(1);
    // available() waits SIM_PERIOD_MS between frames and exits after SIM_FRAMES
    while (radar.available()) std::putchar(radar.read());
}
