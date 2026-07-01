"""Utility functions used across the Personal Productivity Suite."""

from __future__ import annotations

import csv
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
BACKUP_DIR = DATA_DIR / "backups"


def ensure_project_folders() -> None:
    """Create required folders if they do not already exist."""
    DATA_DIR.mkdir(exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)


def now_string() -> str:
    """Return current date and time in a readable format."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def file_timestamp() -> str:
    """Return timestamp that is safe to use inside file names."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def print_header(title: str) -> None:
    """Print a clean CLI heading."""
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)


def pause() -> None:
    """Pause until the user presses Enter."""
    input("\nPress Enter to continue...")


def get_menu_choice(prompt: str, valid_choices: Iterable[str]) -> str:
    """Keep asking until the user enters one of the valid choices."""
    valid_set = {str(choice) for choice in valid_choices}
    while True:
        choice = input(prompt).strip()
        if choice in valid_set:
            return choice
        print(f"Invalid choice. Please enter one of: {', '.join(sorted(valid_set))}")


def input_non_empty(prompt: str) -> str:
    """Read a non-empty string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def input_float(prompt: str) -> float:
    """Read a valid floating-point number from the user."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")


def input_int(prompt: str, minimum: int | None = None) -> int:
    """Read a valid integer from the user."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Please enter a value greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid whole number.")


def read_json(path: Path, default: Any) -> Any:
    """Read JSON safely. Return default when the file is missing or invalid."""
    try:
        if not path.exists():
            return default
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def write_json(path: Path, data: Any) -> None:
    """Write JSON with indentation and UTF-8 support."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def write_text(path: Path, content: str) -> None:
    """Write plain text content."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        file.write(content)


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    """Write rows to a CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def safe_path_from_input(prompt: str) -> Path:
    """Read a folder or file path from input and expand user shortcuts."""
    return Path(input_non_empty(prompt)).expanduser().resolve()


def clear_screen() -> None:
    """Clear the terminal screen. Safe to ignore if terminal does not support it."""
    os.system("cls" if os.name == "nt" else "clear")
