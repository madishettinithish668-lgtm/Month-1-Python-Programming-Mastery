"""Notes manager with JSON persistence and CSV/TXT/JSON export."""

from __future__ import annotations

from pathlib import Path

from .utils import DATA_DIR, file_timestamp, get_menu_choice, input_non_empty, input_int, now_string, pause, print_header, read_json, write_csv, write_json, write_text


class NotesManager:
    """Create, view, search, edit, delete, and export notes."""

    def __init__(self, notes_file: Path | None = None) -> None:
        self.notes_file = notes_file or DATA_DIR / "notes.json"
        self.notes: list[dict[str, str | int]] = read_json(self.notes_file, [])

    def _save_notes(self) -> None:
        write_json(self.notes_file, self.notes)

    def _next_id(self) -> int:
        if not self.notes:
            return 1
        return max(int(note["id"]) for note in self.notes) + 1

    def add_note(self, title: str, content: str) -> dict[str, str | int]:
        timestamp = now_string()
        note = {
            "id": self._next_id(),
            "title": title,
            "content": content,
            "created": timestamp,
            "modified": timestamp,
        }
        self.notes.append(note)
        self._save_notes()
        return note

    def find_note_by_id(self, note_id: int) -> dict[str, str | int] | None:
        for note in self.notes:
            if int(note["id"]) == note_id:
                return note
        return None

    def search_notes(self, keyword: str) -> list[dict[str, str | int]]:
        keyword_lower = keyword.lower()
        return [
            note for note in self.notes
            if keyword_lower in str(note["title"]).lower() or keyword_lower in str(note["content"]).lower()
        ]

    def edit_note(self, note_id: int, new_title: str | None = None, new_content: str | None = None) -> bool:
        note = self.find_note_by_id(note_id)
        if note is None:
            return False
        if new_title is not None and new_title.strip():
            note["title"] = new_title.strip()
        if new_content is not None and new_content.strip():
            note["content"] = new_content.strip()
        note["modified"] = now_string()
        self._save_notes()
        return True

    def delete_note(self, note_id: int) -> bool:
        note = self.find_note_by_id(note_id)
        if note is None:
            return False
        self.notes.remove(note)
        self._save_notes()
        return True

    def _print_note(self, note: dict[str, str | int]) -> None:
        print("-" * 50)
        print(f"ID       : {note['id']}")
        print(f"Title    : {note['title']}")
        print(f"Created  : {note['created']}")
        print(f"Modified : {note['modified']}")
        print("Content  :")
        print(note["content"])

    def view_all_notes(self) -> None:
        print_header("ALL NOTES")
        if not self.notes:
            print("No notes found.")
            return
        for note in self.notes:
            self._print_note(note)

    def export_notes(self) -> None:
        if not self.notes:
            print("No notes available to export.")
            return
        print("\nExport format:")
        print("1. JSON")
        print("2. CSV")
        print("3. TXT")
        choice = get_menu_choice("Choose format: ", ["1", "2", "3"])
        export_dir = DATA_DIR / "exports"
        timestamp = file_timestamp()
        if choice == "1":
            path = export_dir / f"notes_{timestamp}.json"
            write_json(path, self.notes)
        elif choice == "2":
            path = export_dir / f"notes_{timestamp}.csv"
            rows = [
                {
                    "id": note["id"],
                    "title": note["title"],
                    "content": note["content"],
                    "created": note["created"],
                    "modified": note["modified"],
                }
                for note in self.notes
            ]
            write_csv(path, rows, ["id", "title", "content", "created", "modified"])
        else:
            path = export_dir / f"notes_{timestamp}.txt"
            lines = []
            for note in self.notes:
                lines.append(f"ID: {note['id']}")
                lines.append(f"Title: {note['title']}")
                lines.append(f"Created: {note['created']}")
                lines.append(f"Modified: {note['modified']}")
                lines.append("Content:")
                lines.append(str(note["content"]))
                lines.append("-" * 40)
            write_text(path, "\n".join(lines))
        print(f"Notes exported successfully: {path}")

    def run(self) -> None:
        """Interactive notes menu."""
        while True:
            print_header("NOTES MANAGER")
            print("1. View All Notes")
            print("2. Add New Note")
            print("3. Search Notes")
            print("4. Edit Note")
            print("5. Delete Note")
            print("6. Export Notes")
            print("7. Back to Main Menu")
            choice = get_menu_choice("\nEnter choice (1-7): ", [str(i) for i in range(1, 8)])

            if choice == "1":
                self.view_all_notes()
            elif choice == "2":
                print_header("ADD NEW NOTE")
                title = input_non_empty("Enter note title: ")
                print("Enter note content. Finish by pressing Enter on an empty line.")
                lines = []
                while True:
                    line = input()
                    if line == "":
                        break
                    lines.append(line)
                content = "\n".join(lines).strip() or "No content"
                note = self.add_note(title, content)
                print("\nNote added successfully!")
                print(f"Note ID: {note['id']}")
                print(f"Created: {note['created']}")
            elif choice == "3":
                keyword = input_non_empty("Enter search keyword: ")
                results = self.search_notes(keyword)
                print_header("SEARCH RESULTS")
                if not results:
                    print("No matching notes found.")
                for note in results:
                    self._print_note(note)
            elif choice == "4":
                note_id = input_int("Enter note ID to edit: ", minimum=1)
                note = self.find_note_by_id(note_id)
                if note is None:
                    print("Note not found.")
                else:
                    print("Leave title/content empty to keep existing value.")
                    new_title = input(f"New title [{note['title']}]: ").strip()
                    new_content = input("New content: ").strip()
                    self.edit_note(note_id, new_title or None, new_content or None)
                    print("Note updated successfully.")
            elif choice == "5":
                note_id = input_int("Enter note ID to delete: ", minimum=1)
                confirm = input("Are you sure? (yes/no): ").strip().lower()
                if confirm == "yes" and self.delete_note(note_id):
                    print("Note deleted successfully.")
                else:
                    print("Delete cancelled or note not found.")
            elif choice == "6":
                self.export_notes()
            else:
                break
            pause()
