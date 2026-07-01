# Complete Personal Productivity Suite

## 1. Project Overview

The **Complete Personal Productivity Suite** is a Python command-line application that combines multiple daily productivity tools in one place. It includes a calculator, notes manager, timer/stopwatch, file organizer, unit converter, and backup/restore system.

The project is built using **object-oriented programming**, **modular architecture**, **file handling**, **data persistence**, and **error handling**. It is designed as a beginner-friendly but complete academic submission project.

---

## 2. Objectives

- Build a complete productivity application using Python.
- Use separate modules for each tool.
- Store user data permanently across sessions.
- Support JSON, CSV, and TXT file formats.
- Provide a clean menu-based command-line interface.
- Add backup and restore functionality.
- Organize the code in a GitHub-ready folder structure.

---

## 3. Features

### Calculator Tool
- Addition, subtraction, multiplication, division
- Power, modulus, square root
- Stores calculation history in JSON
- Exports history as JSON, CSV, or TXT
- Handles invalid inputs and divide-by-zero errors

### Notes Manager
- Add notes with title and content
- View all notes
- Search notes by title/content
- Edit existing notes
- Delete notes
- Data saved permanently in `data/notes.json`
- Export notes as JSON, CSV, or TXT

### Timer & Stopwatch
- Countdown timer in seconds
- Stopwatch with elapsed time display
- Handles early stopping using `Ctrl+C` for countdown

### File Organizer
- Scans a folder
- Previews file organization
- Moves files into folders by type:
  - Documents
  - Images
  - Videos
  - Audio
  - Code
  - Spreadsheets
  - Presentations
  - Archives
  - Others

### Unit Converter
- Length conversion
- Weight conversion
- Temperature conversion
- Time conversion
- Includes validation for unsupported units

### Backup & Restore
- Creates ZIP backup of data files
- Lists available backups
- Restores saved data from backup ZIP files
- Includes safety check while extracting ZIP files

---

## 4. Technical Requirements Covered

| Requirement | Status |
|---|---|
| Modular architecture | Completed |
| Separate modules for each tool | Completed |
| CSV, JSON, TXT file operations | Completed |
| Error handling | Completed |
| Interactive CLI menu | Completed |
| Data persistence | Completed |
| Reusable modules/packages | Completed |
| Unit conversion and calculations | Completed |
| Backup and restore | Completed |
| GitHub-ready structure | Completed |

---

## 5. Project Structure

```text
personal_productivity_suite_submission/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── utils.py
│   ├── calculator.py
│   ├── notes_manager.py
│   ├── timer_tool.py
│   ├── file_organizer.py
│   ├── unit_converter.py
│   └── backup_restore.py
│
├── data/
│   ├── notes.json
│   ├── calculator_history.json
│   └── backups/
│       └── .gitkeep
│
├── docs/
│   ├── USER_GUIDE.md
│   ├── TECHNICAL_DOCUMENTATION.md
│   └── TROUBLESHOOTING.md
│
├── examples/
│   ├── sample_output.txt
│   └── sample_usage.txt
│
└── tests/
    ├── test_calculator.py
    └── test_unit_converter.py
```

---

## 6. Installation Guide

### Step 1: Install Python

Install Python 3.10 or above from the official Python website.

Check installation:

```bash
python --version
```

or

```bash
python3 --version
```

### Step 2: Download or Clone Project

Download the project folder or clone the GitHub repository.

```bash
git clone <your-repository-link>
cd personal_productivity_suite_submission
```

### Step 3: Install Requirements

This project uses only the Python Standard Library, so no extra packages are required.

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python main.py
```

or

```bash
python3 main.py
```

---

## 7. How to Use

After running `main.py`, the main menu appears:

```text
==================================================
            PERSONAL PRODUCTIVITY SUITE
==================================================
MAIN MENU:
1. Calculator Tool
2. Notes Manager
3. Timer & Stopwatch
4. File Organizer
5. Unit Converter
6. Backup & Restore
7. About Project
8. Exit
```

Enter the number of the tool you want to use.

---

## 8. Data Storage

| Data | File Location |
|---|---|
| Notes | `data/notes.json` |
| Calculator history | `data/calculator_history.json` |
| Exported files | `data/exports/` |
| Backup ZIP files | `data/backups/` |

---

## 9. Testing

Run all tests:

```bash
python -m unittest discover tests
```

Expected result:

```text
OK
```

---

## 10. GitHub Submission Steps

1. Create a new GitHub repository.
2. Upload the full project folder.
3. Make sure these files are included:
   - `README.md`
   - `main.py`
   - `requirements.txt`
   - `modules/`
   - `data/`
   - `docs/`
   - `tests/`
   - `examples/`
4. Add screenshots of the program output if required.
5. Submit the GitHub repository link.

---

## 11. Future Enhancements

- Add graphical user interface using Tkinter or PyQt.
- Add password protection for notes.
- Add cloud backup support.
- Add data analysis dashboard.
- Add reminder notifications.
- Add login system for multiple users.

---

## 12. Conclusion

This project successfully demonstrates Python programming, object-oriented design, modular coding, file handling, data persistence, input validation, and documentation. It is a complete submission-ready project suitable for academic evaluation and GitHub submission.
