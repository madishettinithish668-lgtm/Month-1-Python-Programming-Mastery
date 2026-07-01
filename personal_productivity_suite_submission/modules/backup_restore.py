"""Backup and restore module."""

from __future__ import annotations

import zipfile
from pathlib import Path

from .utils import BACKUP_DIR, DATA_DIR, file_timestamp, get_menu_choice, pause, print_header, safe_path_from_input


class BackupRestore:
    """Create ZIP backups of data files and restore them safely."""

    def create_backup(self) -> Path:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        backup_path = BACKUP_DIR / f"backup_{file_timestamp()}.zip"
        with zipfile.ZipFile(backup_path, "w", zipfile.ZIP_DEFLATED) as zip_file:
            for item in DATA_DIR.rglob("*"):
                if item.is_file() and BACKUP_DIR not in item.parents:
                    zip_file.write(item, item.relative_to(DATA_DIR))
        return backup_path

    def list_backups(self) -> list[Path]:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        return sorted(BACKUP_DIR.glob("backup_*.zip"), reverse=True)

    def restore_backup(self, backup_path: Path) -> None:
        if not backup_path.exists() or not backup_path.is_file():
            raise FileNotFoundError("Backup file not found.")
        if backup_path.suffix.lower() != ".zip":
            raise ValueError("Backup file must be a .zip file.")

        DATA_DIR.mkdir(exist_ok=True)
        with zipfile.ZipFile(backup_path, "r") as zip_file:
            for member in zip_file.infolist():
                target_path = (DATA_DIR / member.filename).resolve()
                if not str(target_path).startswith(str(DATA_DIR.resolve())):
                    raise ValueError("Unsafe backup file detected.")
            zip_file.extractall(DATA_DIR)

    def run(self) -> None:
        while True:
            print_header("BACKUP & RESTORE")
            print("1. Create Backup")
            print("2. List Backups")
            print("3. Restore Backup")
            print("4. Back to Main Menu")
            choice = get_menu_choice("\nEnter choice (1-4): ", ["1", "2", "3", "4"])
            try:
                if choice == "1":
                    backup_path = self.create_backup()
                    print(f"Backup created successfully: {backup_path}")
                elif choice == "2":
                    backups = self.list_backups()
                    if not backups:
                        print("No backups found.")
                    for index, backup in enumerate(backups, start=1):
                        print(f"{index}. {backup.name}")
                elif choice == "3":
                    print("You can enter a full backup path or choose from existing backups.")
                    backups = self.list_backups()
                    for index, backup in enumerate(backups, start=1):
                        print(f"{index}. {backup.name}")
                    path = safe_path_from_input("Enter backup zip path: ")
                    confirm = input("Restore will overwrite matching data files. Continue? (yes/no): ").strip().lower()
                    if confirm == "yes":
                        self.restore_backup(path)
                        print("Backup restored successfully.")
                    else:
                        print("Restore cancelled.")
                else:
                    break
            except (FileNotFoundError, ValueError, zipfile.BadZipFile, OSError) as error:
                print(f"Error: {error}")
            pause()
