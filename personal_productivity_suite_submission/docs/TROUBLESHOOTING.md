# Troubleshooting Guide

## 1. Python is not recognized

Use this command to check Python:

```bash
python --version
```

If it does not work, install Python and enable **Add Python to PATH** during installation.

---

## 2. `ModuleNotFoundError`

Make sure you are running the program from the main project folder.

Correct:

```bash
cd personal_productivity_suite_submission
python main.py
```

Wrong:

```bash
cd modules
python calculator.py
```

---

## 3. Notes are not saving

Check whether the `data/` folder exists. The program creates it automatically, but do not delete it while the program is running.

---

## 4. File organizer is not moving files

Possible reasons:

- The folder path is wrong.
- The file is currently open in another app.
- You do not have permission to modify the folder.

Try with a test folder first.

---

## 5. Backup restore failed

Use only backup ZIP files created by this project. Do not use unknown ZIP files.

---

## 6. Timer display looks stuck

The countdown uses the same terminal line to update the time. Wait until the countdown ends or press `Ctrl+C` to stop it.
