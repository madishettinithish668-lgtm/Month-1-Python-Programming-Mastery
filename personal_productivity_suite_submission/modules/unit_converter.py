"""Unit converter for common daily-use conversions."""

from __future__ import annotations

from .utils import get_menu_choice, input_float, pause, print_header


class UnitConverter:
    """Convert length, weight, temperature, and time units."""

    LENGTH_TO_METER = {
        "meter": 1,
        "kilometer": 1000,
        "centimeter": 0.01,
        "millimeter": 0.001,
        "inch": 0.0254,
        "foot": 0.3048,
        "mile": 1609.344,
    }

    WEIGHT_TO_KG = {
        "kilogram": 1,
        "gram": 0.001,
        "pound": 0.45359237,
        "ounce": 0.028349523125,
    }

    TIME_TO_SECOND = {
        "second": 1,
        "minute": 60,
        "hour": 3600,
        "day": 86400,
    }

    def convert_by_factor(self, value: float, from_unit: str, to_unit: str, factors: dict[str, float]) -> float:
        if from_unit not in factors or to_unit not in factors:
            raise ValueError("Unsupported unit selected.")
        base_value = value * factors[from_unit]
        return base_value / factors[to_unit]

    def convert_temperature(self, value: float, from_unit: str, to_unit: str) -> float:
        from_unit = from_unit.lower()
        to_unit = to_unit.lower()
        valid = {"celsius", "fahrenheit", "kelvin"}
        if from_unit not in valid or to_unit not in valid:
            raise ValueError("Unsupported temperature unit.")

        if from_unit == "celsius":
            celsius = value
        elif from_unit == "fahrenheit":
            celsius = (value - 32) * 5 / 9
        else:
            celsius = value - 273.15

        if to_unit == "celsius":
            return celsius
        if to_unit == "fahrenheit":
            return (celsius * 9 / 5) + 32
        return celsius + 273.15

    def _unit_menu(self, units: list[str]) -> str:
        for index, unit in enumerate(units, start=1):
            print(f"{index}. {unit.title()}")
        choice = get_menu_choice("Choose unit: ", [str(i) for i in range(1, len(units) + 1)])
        return units[int(choice) - 1]

    def _run_factor_conversion(self, title: str, factors: dict[str, float]) -> None:
        print_header(title)
        units = list(factors.keys())
        value = input_float("Enter value: ")
        print("\nFrom unit:")
        from_unit = self._unit_menu(units)
        print("\nTo unit:")
        to_unit = self._unit_menu(units)
        result = self.convert_by_factor(value, from_unit, to_unit, factors)
        print(f"\n{value} {from_unit} = {result:.6g} {to_unit}")

    def _run_temperature_conversion(self) -> None:
        print_header("TEMPERATURE CONVERSION")
        units = ["celsius", "fahrenheit", "kelvin"]
        value = input_float("Enter temperature: ")
        print("\nFrom unit:")
        from_unit = self._unit_menu(units)
        print("\nTo unit:")
        to_unit = self._unit_menu(units)
        result = self.convert_temperature(value, from_unit, to_unit)
        print(f"\n{value} {from_unit} = {result:.2f} {to_unit}")

    def run(self) -> None:
        while True:
            print_header("UNIT CONVERTER")
            print("1. Length")
            print("2. Weight")
            print("3. Temperature")
            print("4. Time")
            print("5. Back to Main Menu")
            choice = get_menu_choice("\nEnter choice (1-5): ", ["1", "2", "3", "4", "5"])
            try:
                if choice == "1":
                    self._run_factor_conversion("LENGTH CONVERSION", self.LENGTH_TO_METER)
                elif choice == "2":
                    self._run_factor_conversion("WEIGHT CONVERSION", self.WEIGHT_TO_KG)
                elif choice == "3":
                    self._run_temperature_conversion()
                elif choice == "4":
                    self._run_factor_conversion("TIME CONVERSION", self.TIME_TO_SECOND)
                else:
                    break
            except ValueError as error:
                print(f"Error: {error}")
            pause()
