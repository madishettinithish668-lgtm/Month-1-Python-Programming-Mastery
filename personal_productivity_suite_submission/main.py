"""Main entry point for the Personal Productivity Suite."""

from __future__ import annotations

from modules.backup_restore import BackupRestore
from modules.calculator import Calculator
from modules.file_organizer import FileOrganizer
from modules.notes_manager import NotesManager
from modules.timer_tool import TimerTool
from modules.unit_converter import UnitConverter
from modules.utils import ensure_project_folders, get_menu_choice, pause, print_header


class ProductivitySuite:
    """Unified application that connects all productivity tools."""

    def __init__(self) -> None:
        ensure_project_folders()
        self.calculator = Calculator()
        self.notes_manager = NotesManager()
        self.timer_tool = TimerTool()
        self.file_organizer = FileOrganizer()
        self.unit_converter = UnitConverter()
        self.backup_restore = BackupRestore()

    def show_about(self) -> None:
        print_header("ABOUT PROJECT")
        print("Project Name : Complete Personal Productivity Suite")
        print("Language     : Python")
        print("Interface    : Command-Line Interface")
        print("Design       : Object-Oriented Programming with reusable modules")
        print("Storage      : JSON, CSV, TXT files")
        print("Tools        : Calculator, Notes, Timer, File Organizer, Unit Converter, Backup & Restore")

    def run(self) -> None:
        while True:
            print_header("PERSONAL PRODUCTIVITY SUITE")
            print("MAIN MENU:")
            print("1. Calculator Tool")
            print("2. Notes Manager")
            print("3. Timer & Stopwatch")
            print("4. File Organizer")
            print("5. Unit Converter")
            print("6. Backup & Restore")
            print("7. About Project")
            print("8. Exit")
            choice = get_menu_choice("\nEnter your choice (1-8): ", [str(i) for i in range(1, 9)])

            if choice == "1":
                self.calculator.run()
            elif choice == "2":
                self.notes_manager.run()
            elif choice == "3":
                self.timer_tool.run()
            elif choice == "4":
                self.file_organizer.run()
            elif choice == "5":
                self.unit_converter.run()
            elif choice == "6":
                self.backup_restore.run()
            elif choice == "7":
                self.show_about()
                pause()
            else:
                print("\nThank you for using Personal Productivity Suite. Goodbye!")
                break


if __name__ == "__main__":
    app = ProductivitySuite()
    app.run()
