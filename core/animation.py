from __future__ import annotations

import os
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFERENCES = ROOT / "config" / "preferences.env"
ESC = "\x1b["
GREEN = ESC + "92m"
DARK_GREEN = ESC + "32m"
CYAN = ESC + "96m"
YELLOW = ESC + "93m"
DIM = ESC + "2m"
RESET = ESC + "0m"


def _enable_terminal_animation() -> bool:
    """Enable ANSI rendering on modern Windows CMD/Windows Terminal."""
    if not sys.stdout.isatty():
        return False
    if os.name != "nt":
        return os.environ.get("TERM", "") != "dumb"
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False
        return bool(kernel32.SetConsoleMode(handle, mode.value | 0x0004))
    except Exception:
        return False


def animations_enabled() -> bool:
    if os.environ.get("GRASSY_SKIP_ANIMATION") == "1":
        return False
    if not PREFERENCES.exists():
        return True
    for line in PREFERENCES.read_text(encoding="utf-8").splitlines():
        if line.strip().upper().startswith("ANIMATIONS="):
            return line.split("=", 1)[1].strip().upper() not in {"OFF", "0", "FALSE", "NO"}
    return True


def set_animations(enabled: bool) -> None:
    PREFERENCES.parent.mkdir(parents=True, exist_ok=True)
    PREFERENCES.write_text(
        "# Local display preference. This file is ignored by Git.\n"
        f"ANIMATIONS={'ON' if enabled else 'OFF'}\n",
        encoding="utf-8",
    )


def _skip_pressed() -> bool:
    if os.name != "nt":
        return False
    try:
        import msvcrt
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            return key.lower() == "s"
    except Exception:
        return False
    return False


def _pause(seconds: float) -> bool:
    end = time.perf_counter() + seconds
    while time.perf_counter() < end:
        if _skip_pressed():
            return True
        time.sleep(0.025)
    return False


def _line(text: str) -> None:
    sys.stdout.write("\r" + ESC + "2K" + text)
    sys.stdout.flush()


def _finish_line() -> None:
    sys.stdout.write("\n")
    sys.stdout.flush()


def play_startup() -> None:
    """A short multi-stage ASCII boot sequence. Press S to skip at any time."""
    if not _enable_terminal_animation():
        return

    sys.stdout.write(ESC + "?25l")
    try:
        _line(CYAN + " [BOOT 01/05] " + RESET + "Waking the Grass.exe process...")
        if _pause(0.35):
            return
        _finish_line()

        _line(DARK_GREEN + " [SEED] " + RESET + "Planting command-line roots")
        frames = [
            "       .",
            "       |",
            "      \\|/",
            "       |",
            "      / \\",
            "     /___\\   *",
        ]
        for frame in frames:
            _line(DARK_GREEN + " [SEED] " + RESET + "Growing your lab " + GREEN + frame + RESET)
            if _pause(0.12):
                return
        _finish_line()

        spinner = ["|", "/", "-", "\\"]
        for i in range(24):
            _line(CYAN + " [CORE] " + RESET + f"Loading terminal modules {spinner[i % 4]}  " + DIM + "please admire the pixels" + RESET)
            if _pause(0.055):
                return
        _finish_line()

        _line(GREEN + " [SYSTEM] " + RESET + "Compiling confidence ")
        for i in range(31):
            filled = i + 1
            bar = "#" * filled + "." * (30 - filled)
            percent = int(filled / 30 * 100)
            _line(GREEN + " [SYSTEM] " + RESET + f"Compiling confidence [{bar}] {percent:3d}%")
            if _pause(0.035):
                return
        _finish_line()

        messages = [
            "[CHECK] SQL scripts: standing by",
            "[CHECK] Socket labs: standing by",
            "[CHECK] PCAP tools: standing by",
            "[CHECK] Excuses: not found",
        ]
        for message in messages:
            _line(DARK_GREEN + " " + message + RESET)
            if _pause(0.16):
                return
            _finish_line()

        rain = "".join(random.choice("01ABCDEF") for _ in range(42))
        _line(GREEN + " [SECURE CHANNEL] " + RESET + DIM + rain + RESET)
        if _pause(0.22):
            return
        _finish_line()
        _line(YELLOW + " [GRASSY ONLINE] " + RESET + "Ready. Your bugs have been notified.")
        _finish_line()
        _pause(0.35)
    finally:
        sys.stdout.write(RESET + ESC + "?25h")
        sys.stdout.flush()


def show_animation_preview() -> None:
    print()
    play_startup()
    print()
