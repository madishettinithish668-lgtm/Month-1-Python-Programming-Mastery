# User Guide

## Running the Project

Open terminal inside the project folder and run:

```bash
python main.py
```

The main menu will open. Enter a number from the menu to use a tool.

---

## Calculator Tool

Use this tool for basic mathematical operations.

Available options:

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Power
6. Modulus
7. Square Root
8. View History
9. Export History
10. Clear History
11. Back to Main Menu

Calculator history is stored in:

```text
data/calculator_history.json
```

---

## Notes Manager

Use this tool to manage personal notes.

Available options:

1. View All Notes
2. Add New Note
3. Search Notes
4. Edit Note
5. Delete Note
6. Export Notes
7. Back to Main Menu

Notes are stored in:

```text
data/notes.json
```

---

## Timer & Stopwatch

Use the countdown timer by entering seconds.

Use the stopwatch by pressing Enter to start and pressing Enter again to stop.

---

## File Organizer

This tool organizes files inside a selected folder.

Steps:

1. Select preview option first.
2. Enter the folder path.
3. Check where the files will move.
4. Select organize option.
5. Confirm by typing `yes`.

Example folder path on Windows:

```text
C:\Users\YourName\Downloads
```

Example folder path on macOS/Linux:

```text
/home/username/Downloads
```

---

## Unit Converter

Available conversion categories:

1. Length
2. Weight
3. Temperature
4. Time

Choose source unit and destination unit, then enter the value.

---

## Backup & Restore

Backup creates a ZIP file of your data.

Backup files are saved in:

```text
data/backups/
```

Use restore only when you want to bring back old saved data.
