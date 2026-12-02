#!/bin/sh
# Emulated XIAO ESP32-C3: QEMU boots the flashed firmware image.
#   UART0 (Serial, the serial monitor) -> this terminal
#   UART1 (radarSerial)                -> TCP socket, fed by radar_feeder.py
# The container stops when the feeder has sent SIM_FRAMES frames (0 = never).
set -e

PORT="${RADAR_PORT:-5555}"

qemu-system-riscv32 -nographic -M esp32c3 \
    -drive file=/firmware/Radar2460Calibration.ino.merged.bin,if=mtd,format=raw \
    -serial mon:stdio \
    -serial "tcp:127.0.0.1:${PORT},server=on,wait=off" &
QEMU_PID=$!

python3 /emulator/radar_feeder.py
kill "$QEMU_PID" 2>/dev/null || true
wait "$QEMU_PID" 2>/dev/null || true
