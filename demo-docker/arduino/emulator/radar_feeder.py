"""Fake LD2460 radar wired to the emulated board's UART1 (radar port).

QEMU exposes UART1 as a TCP socket. This script connects to it and forwards the
frames produced by radar-feed, the project's radar simulator (host/radar_sim.cpp),
so the emulated board gets exactly the frames the native build gets: same SIM_*
variables (SIM_FRAMES, SIM_PERIOD_MS, SIM_TARGETS, SIM_SCENARIO, SIM_SPEED,
SIM_FAULTS). Fault notices from the simulator go to stderr, as in the native build.
"""

import os
import socket
import subprocess
import time


def connect(port):
    # QEMU opens the socket a moment after it starts: retry for a while
    for _ in range(100):
        try:
            return socket.create_connection(("127.0.0.1", port))
        except OSError:
            time.sleep(0.1)
    raise SystemExit(f"[feeder] no UART1 socket on port {port}")


def main():
    sock = connect(int(os.environ.get("RADAR_PORT", "5555")))

    # Leave the firmware time to boot and open UART1 before the first frame
    time.sleep(int(os.environ.get("BOOT_DELAY_MS", "1500")) / 1000)

    feed = subprocess.Popen([os.environ.get("RADAR_FEED", "radar-feed")], stdout=subprocess.PIPE)
    while chunk := feed.stdout.read1(4096):
        sock.sendall(chunk)
    feed.wait()
    # Let the last frame be printed before the container stops
    time.sleep(0.5)


if __name__ == "__main__":
    main()
