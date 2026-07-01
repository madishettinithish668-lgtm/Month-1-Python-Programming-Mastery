"""File organizer module."""

from __future__ import annotations

import shutil
from pathlib import Path

from .utils import get_menu_choice, pause, print_header, safe_path_from_input


class FileOrganizer:
    """Organize files in a folder into category-based subfolders."""

    CATEGORIES = {
        "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
        "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
        "Presentations": {".ppt", ".pptx", ".odp"},
        "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
        "Videos": {".mp4", ".mkv", ".mov", ".avi", ".wmv"},
        "Audio": {".mp3", ".wav", ".m4a", ".aac", ".flac"},
        "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
        "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json", ".xml"},
    }

    def get_category(self, file_path: Path) -> str:
        suffix = file_path.suffix.lower()
        for category, extensions in self.CATEGORIES.items():
            if suffix in extensions:
                return category
        return "Others"

    def scan_folder(self, folder_path: Path) -> list[tuple[Path, str]]:
        if not folder_path.exists():
            raise FileNotFoundError("Folder does not exist.")
        if not folder_path.is_dir():
            raise NotADirectoryError("Given path is not a folder.")
        result: list[tuple[Path, str]] = []
        for item in folder_path.iterdir():
            if item.is_file() and not item.name.startswith("."):
                result.append((item, self.get_category(item)))
        return result

    def preview(self, folder_path: Path) -> None:
        files = self.scan_folder(folder_path)
        print_header("FILE ORGANIZER PREVIEW")
        if not files:
            print("No files found in this folder.")
            return
        for file_path, category in files:
            print(f"{file_path.name}  ->  {category}/")

    def organize(self, folder_path: Path) -> int:
        files = self.scan_folder(folder_path)
        moved_count = 0
        for file_path, category in files:
            target_folder = folder_path / category
            target_folder.mkdir(exist_ok=True)
            target_path = target_folder / file_path.name
            counter = 1
            while target_path.exists():
                target_path = target_folder / f"{file_path.stem}_{counter}{file_path.suffix}"
                counter += 1
            shutil.move(str(file_path), str(target_path))
            moved_count += 1
        return moved_count

    def run(self) -> None:
        while True:
            print_header("FILE ORGANIZER")
            print("1. Preview Organization")
            print("2. Organize Folder")
            print("3. Back to Main Menu")
            choice = get_menu_choice("\nEnter choice (1-3): ", ["1", "2", "3"])
            if choice == "3":
                break
            folder_path = safe_path_from_input("Enter folder path: ")
            try:
                if choice == "1":
                    self.preview(folder_path)
                else:
                    self.preview(folder_path)
                    confirm = input("\nMove files into these folders? (yes/no): ").strip().lower()
                    if confirm == "yes":
                        moved_count = self.organize(folder_path)
                        print(f"Organization completed. Files moved: {moved_count}")
                    else:
                        print("Organization cancelled.")
            except (FileNotFoundError, NotADirectoryError, PermissionError, OSError) as error:
                print(f"Error: {error}")
            pause()
