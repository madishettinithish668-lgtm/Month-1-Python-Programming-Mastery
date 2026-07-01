# Technical Documentation

## Architecture

The project follows a modular object-oriented architecture. Each tool is implemented as a separate class inside a separate Python module.

| Module | Class | Responsibility |
|---|---|---|
| `calculator.py` | `Calculator` | Performs calculations and stores history |
| `notes_manager.py` | `NotesManager` | Handles notes CRUD operations |
| `timer_tool.py` | `TimerTool` | Provides timer and stopwatch |
| `file_organizer.py` | `FileOrganizer` | Organizes files by extension |
| `unit_converter.py` | `UnitConverter` | Converts values between units |
| `backup_restore.py` | `BackupRestore` | Creates and restores data backups |
| `utils.py` | Utility functions | Shared input, output, JSON, CSV, TXT helpers |

---

## Data Persistence

The project stores data in JSON files so that information remains available after closing and reopening the application.

Main data files:

- `data/notes.json`
- `data/calculator_history.json`

---

## File Handling

The project uses three formats:

- JSON for structured data storage
- CSV for spreadsheet-compatible exports
- TXT for simple readable exports

The helper functions in `utils.py` handle reading and writing files safely.

---

## Error Handling

The project handles common errors such as:

- Invalid menu choices
- Invalid number input
- Division by zero
- Missing files
- Invalid folder paths
- ZIP extraction safety issues
- Unsupported unit conversions

---

## Main Program Flow

1. `main.py` starts the application.
2. `ProductivitySuite` object is created.
3. Required folders are created using `ensure_project_folders()`.
4. The main menu is displayed.
5. Based on user choice, the selected module menu is opened.
6. Data is saved automatically where needed.

---

## Testing

Unit tests are available for calculator and unit converter modules.

Run tests:

```bash
python -m unittest discover tests
```
