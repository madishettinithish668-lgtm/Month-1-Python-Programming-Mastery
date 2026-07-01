"""Calculator tool with persistent calculation history."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Callable

from .utils import DATA_DIR, file_timestamp, input_float, get_menu_choice, now_string, pause, print_header, read_json, write_csv, write_json, write_text


class Calculator:
    """Basic calculator that stores every calculation in a JSON file."""

    def __init__(self, history_file: Path | None = None) -> None:
        self.history_file = history_file or DATA_DIR / "calculator_history.json"
        self.history: list[dict[str, str | float]] = read_json(self.history_file, [])

    def _save_history(self) -> None:
        write_json(self.history_file, self.history)

    def _record(self, expression: str, result: float) -> None:
        self.history.append({
            "time": now_string(),
            "expression": expression,
            "result": result,
        })
        self._save_history()

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

    def power(self, a: float, b: float) -> float:
        return a ** b

    def modulus(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot take modulus by zero.")
        return a % b

    def square_root(self, a: float) -> float:
        if a < 0:
            raise ValueError("Cannot calculate square root of a negative number.")
        return math.sqrt(a)

    def calculate_binary(self, symbol: str, operation: Callable[[float, float], float]) -> None:
        """Read two numbers, run operation, display and store result."""
        try:
            a = input_float("Enter first number: ")
            b = input_float("Enter second number: ")
            result = operation(a, b)
            expression = f"{a} {symbol} {b}"
            self._record(expression, result)
            print(f"\nResult: {expression} = {result}")
        except (ValueError, ZeroDivisionError) as error:
            print(f"Error: {error}")

    def calculate_square_root(self) -> None:
        try:
            value = input_float("Enter number: ")
            result = self.square_root(value)
            expression = f"sqrt({value})"
            self._record(expression, result)
            print(f"\nResult: {expression} = {result}")
        except ValueError as error:
            print(f"Error: {error}")

    def show_history(self) -> None:
        print_header("CALCULATION HISTORY")
        if not self.history:
            print("No calculations found yet.")
            return
        for index, item in enumerate(self.history, start=1):
            print(f"{index}. [{item['time']}] {item['expression']} = {item['result']}")

    def clear_history(self) -> None:
        confirm = input("Clear all calculator history? (yes/no): ").strip().lower()
        if confirm == "yes":
            self.history = []
            self._save_history()
            print("Calculator history cleared.")
        else:
            print("Cancelled.")

    def export_history(self) -> None:
        if not self.history:
            print("No history available to export.")
            return
        print("\nExport format:")
        print("1. JSON")
        print("2. CSV")
        print("3. TXT")
        choice = get_menu_choice("Choose format: ", ["1", "2", "3"])
        export_dir = DATA_DIR / "exports"
        timestamp = file_timestamp()
        if choice == "1":
            path = export_dir / f"calculator_history_{timestamp}.json"
            write_json(path, self.history)
        elif choice == "2":
            path = export_dir / f"calculator_history_{timestamp}.csv"
            rows = [{"time": row["time"], "expression": row["expression"], "result": row["result"]} for row in self.history]
            write_csv(path, rows, ["time", "expression", "result"])
        else:
            path = export_dir / f"calculator_history_{timestamp}.txt"
            lines = [f"[{row['time']}] {row['expression']} = {row['result']}" for row in self.history]
            write_text(path, "\n".join(lines))
        print(f"History exported successfully: {path}")

    def run(self) -> None:
        """Interactive calculator menu."""
        while True:
            print_header("CALCULATOR TOOL")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            print("5. Power")
            print("6. Modulus")
            print("7. Square Root")
            print("8. View History")
            print("9. Export History")
            print("10. Clear History")
            print("11. Back to Main Menu")
            choice = get_menu_choice("\nEnter your choice (1-11): ", [str(i) for i in range(1, 12)])

            if choice == "1":
                self.calculate_binary("+", self.add)
            elif choice == "2":
                self.calculate_binary("-", self.subtract)
            elif choice == "3":
                self.calculate_binary("*", self.multiply)
            elif choice == "4":
                self.calculate_binary("/", self.divide)
            elif choice == "5":
                self.calculate_binary("^", self.power)
            elif choice == "6":
                self.calculate_binary("%", self.modulus)
            elif choice == "7":
                self.calculate_square_root()
            elif choice == "8":
                self.show_history()
            elif choice == "9":
                self.export_history()
            elif choice == "10":
                self.clear_history()
            else:
                break
            pause()
