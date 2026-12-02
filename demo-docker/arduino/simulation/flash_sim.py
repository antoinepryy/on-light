"""Flash-time model for XIAO ESP32-C3 boards flashed with esptool over native USB.

Not a measurement: a model whose parameters are estimates (see PARAMETERS). Each
phase of an esptool run is modelled, then N boards are flashed in parallel:

  connect + reset      fixed per board
  transfer             compressed bytes / USB rate (rate shared on a single-TT hub)
  erase                erased bytes / erase rate (on the board: parallel, never shared)
  write                written bytes / write rate (on the board)
  verify               MD5 computed by the board over what was written

Usage: python3 flash_sim.py            (all tables)
       python3 flash_sim.py --csv      (one CSV line per scenario, for charts)
       python3 flash_sim.py --png      (chart of a 10-board batch in flash_sim.png)
"""

import sys

KB = 1024
MB = 1024 * KB

# ---------------------------------------------------------------------------
# PARAMETERS (estimates: replace with measurements from a real board)
# ---------------------------------------------------------------------------
CONNECT_S = 1.5             # open port, sync with the ROM, load the stub, final reset
USB_RATE = 400 * KB         # esptool data rate per board on USB Serial/JTAG (full speed)
SINGLE_TT_TOTAL = 1000 * KB  # usable full-speed bandwidth shared by a whole single-TT hub
ERASE_RATE = 430 * KB       # 64 KB block erase in ~0.15 s (typical SPI NOR flash)
WRITE_RATE = 500 * KB       # 256-byte page program in ~0.5 ms
VERIFY_RATE = 8 * MB        # MD5 on the chip
CODE_RATIO = 0.56           # compressed / raw for code (measured on this sketch: 150/269 KB)
FLASH_SIZE = 4 * MB         # XIAO ESP32-C3
BOOTLOADER = 18 * KB        # measured on this sketch
PARTITIONS = 3 * KB
APP_OFFSET = 0x10000        # app starts at 64 KB; merged.bin pads everything to FLASH_SIZE
ENDPOINTS_PER_BOARD = 5     # CDC serial + JTAG interfaces of USB Serial/JTAG
CONTROLLER_ENDPOINTS = 96   # common xHCI implementation limit
HANDLING_S = 4              # operator: plug + unplug one board

APP_SIZES = [100 * KB, 269 * KB, 512 * KB, 1 * MB, 1280 * KB, 3 * MB]  # 269 KB = this sketch
BOARD_COUNTS = [1, 5, 10, 20, 40]


def round_up(n, block):
    return -(-n // block) * block


def one_board(app, merged, boards_on_hub, single_tt):
    """Seconds for one board, with `boards_on_hub` boards flashing at the same time."""
    if merged:
        written = FLASH_SIZE                      # padding is written and erased too
        compressed = (BOOTLOADER + PARTITIONS + app) * CODE_RATIO  # padding compresses to ~0
    else:
        written = BOOTLOADER + PARTITIONS + app
        compressed = written * CODE_RATIO
    erased = round_up(written, 4 * KB)

    rate = USB_RATE
    if single_tt:
        rate = min(USB_RATE, SINGLE_TT_TOTAL / boards_on_hub)

    return {
        "connect": CONNECT_S,
        "transfer": compressed / rate,
        "erase": erased / ERASE_RATE,
        "write": written / WRITE_RATE,
        "verify": written / VERIFY_RATE,
    }


def total(phases):
    return sum(phases.values())


def max_boards_per_controller():
    return CONTROLLER_ENDPOINTS // ENDPOINTS_PER_BOARD


def boards_per_hour(n, seconds):
    cycle = n * HANDLING_S + seconds
    return 3600 * n / cycle


def kb(n):
    return f"{n / KB:,.0f} Ko".replace(",", " ")


def print_tables():
    print("Hypothèses (estimations, pas des mesures) :")
    print(f"  connexion {CONNECT_S} s, USB {USB_RATE // KB} Ko/s par carte, "
          f"hub single-TT {SINGLE_TT_TOTAL // KB} Ko/s partagés,")
    print(f"  effacement {ERASE_RATE // KB} Ko/s, écriture {WRITE_RATE // KB} Ko/s, "
          f"compression du code x{CODE_RATIO}, manipulation {HANDLING_S} s par carte")
    print(f"  limite contrôleur : {CONTROLLER_ENDPOINTS} endpoints / {ENDPOINTS_PER_BOARD} "
          f"= {max_boards_per_controller()} cartes par contrôleur USB\n")

    print("1. Une carte : détail par phase (fichiers séparés | merged.bin)")
    print(f"{'app':>9} | {'connex.':>7} {'transf.':>7} {'effac.':>7} {'écrit.':>7} {'vérif.':>7} "
          f"{'TOTAL':>7} | {'merged':>7}")
    for app in APP_SIZES:
        p = one_board(app, False, 1, False)
        m = total(one_board(app, True, 1, False))
        print(f"{kb(app):>9} | " + " ".join(f"{v:6.1f}s" for v in p.values())
              + f" {total(p):6.1f}s | {m:6.1f}s")

    for merged in (False, True):
        label = "merged.bin (4 Mo)" if merged else "fichiers séparés"
        print(f"\n2. N cartes en parallèle, {label} : durée du lot en secondes "
              "(multi-TT / single-TT)")
        print(f"{'app':>9} | " + " | ".join(f"{'N=' + str(n):>11}" for n in BOARD_COUNTS))
        for app in APP_SIZES:
            cells = []
            for n in BOARD_COUNTS:
                multi = total(one_board(app, merged, n, False))
                single = total(one_board(app, merged, n, True))
                cells.append(f"{multi:4.1f} /{single:5.1f}")
            print(f"{kb(app):>9} | " + " | ".join(f"{c:>11}" for c in cells))

    print("\n3. Débit d'un poste (cartes par heure, manipulation comprise, hub multi-TT, "
          "fichiers séparés)")
    print(f"{'app':>9} | " + " | ".join(f"{'N=' + str(n):>7}" for n in BOARD_COUNTS))
    for app in APP_SIZES:
        cells = [f"{boards_per_hour(n, total(one_board(app, False, n, False))):7.0f}"
                 for n in BOARD_COUNTS]
        print(f"{kb(app):>9} | " + " | ".join(cells))
    limit = max_boards_per_controller()
    print(f"\nAu-delà de {limit} cartes, il faut un 2e contrôleur USB (autre port du Mac "
          "ou autre poste).")


def print_csv():
    print("app_kb,boards,mode,hub,seconds,boards_per_hour")
    for app in APP_SIZES:
        for n in BOARD_COUNTS:
            for merged in (False, True):
                for single in (False, True):
                    s = total(one_board(app, merged, n, single))
                    print(f"{app // KB},{n},{'merged' if merged else 'separate'},"
                          f"{'single-TT' if single else 'multi-TT'},{s:.2f},"
                          f"{boards_per_hour(n, s):.0f}")


def save_png(path="flash_sim.png", boards=10):
    """Grouped bars: batch duration per app size, for the 4 mode x hub scenarios."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    scenarios = [
        ("Fichiers séparés, hub multi-TT", False, False, "#2a6fdb"),
        ("Fichiers séparés, hub single-TT", False, True, "#8fb5f0"),
        ("merged.bin, hub multi-TT", True, False, "#d9622b"),
        ("merged.bin, hub single-TT", True, True, "#f0b08f"),
    ]
    labels = [kb(a) + (" (ce croquis)" if a == 269 * KB else "") for a in APP_SIZES]
    width = 0.2

    fig, ax = plt.subplots(figsize=(11, 6), dpi=150)
    for i, (name, merged, single, color) in enumerate(scenarios):
        values = [total(one_board(app, merged, boards, single)) for app in APP_SIZES]
        xs = [j + (i - 1.5) * width for j in range(len(APP_SIZES))]
        bars = ax.bar(xs, values, width, label=name, color=color)
        ax.bar_label(bars, fmt="%.0f", fontsize=7, padding=2)

    ax.set_xticks(range(len(APP_SIZES)), labels)
    ax.set_xlabel("Taille du programme (app)")
    ax.set_ylabel("Durée du lot (s)")
    ax.set_title(f"Flash de {boards} cartes XIAO ESP32-C3 en parallèle (modèle, pas une mesure)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(path)
    print(f"Graphique enregistré : {path}")


if __name__ == "__main__":
    if "--csv" in sys.argv:
        print_csv()
    elif "--png" in sys.argv:
        save_png()
    else:
        print_tables()
