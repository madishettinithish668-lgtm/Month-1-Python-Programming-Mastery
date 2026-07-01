"""Timer and stopwatch tool."""

from __future__ import annotations

import time

from .utils import get_menu_choice, input_int, pause, print_header


class TimerTool:
    """Provides countdown timer and stopwatch features."""

    def countdown(self, seconds: int) -> None:
        if seconds <= 0:
            print("Seconds must be greater than zero.")
            return
        print("\nCountdown started. Press Ctrl+C to stop early.")
        try:
            for remaining in range(seconds, 0, -1):
                mins, secs = divmod(remaining, 60)
                print(f"Remaining: {mins:02d}:{secs:02d}", end="\r")
                time.sleep(1)
            print("Remaining: 00:00")
            print("Time is up!")
        except KeyboardInterrupt:
            print("\nTimer stopped by user.")

    def stopwatch(self) -> None:
        print("\nStopwatch started. Press Enter to stop.")
        start = time.monotonic()
        input()
        elapsed = time.monotonic() - start
        mins, secs = divmod(int(elapsed), 60)
        hours, mins = divmod(mins, 60)
        print(f"Elapsed time: {hours:02d}:{mins:02d}:{secs:02d}")

    def run(self) -> None:
        while True:
            print_header("TIMER & STOPWATCH")
            print("1. Countdown Timer")
            print("2. Stopwatch")
            print("3. Back to Main Menu")
            choice = get_menu_choice("\nEnter choice (1-3): ", ["1", "2", "3"])
            if choice == "1":
                seconds = input_int("Enter countdown time in seconds: ", minimum=1)
                self.countdown(seconds)
            elif choice == "2":
                self.stopwatch()
            else:
                break
            pause()
