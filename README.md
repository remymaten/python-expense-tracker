# DecodeLabs Python Programming Internship — Project 2
## Expense Tracker

A command-line Expense Tracker developed in Python for Project 2 of the DecodeLabs Python Programming Industrial Training Kit.

## Project objective

The core assignment is to accept expense amounts, accumulate them using an accumulator, and display the total amount spent.

## Features

- Accepts multiple expense amounts from the user.
- Converts input to decimal numbers with `float()`.
- Uses a `while` loop to accept entries until the user types `quit`.
- Handles invalid numeric input with `try` / `except`.
- Calculates and displays the running total and final total.
- Counts the number of valid expenses.
- Calculates the average when at least one expense has been entered.
- Stores entries in a list and displays a numbered expense history.
- Saves the current run's expense entries to `expenses.txt`.

## Requirements

- Python 3
- No third-party packages are required.

## How to run

Open a terminal in this folder and run:

```bash
python expense_tracker.py
```

Enter expense amounts as numbers, for example `250.50`. Do not include currency symbols or thousands separators. Type `quit` when you have finished entering expenses.

## Example input

```text
200
350
150
quit
```

The application should calculate a total of 700.00, count three expenses, and calculate an average of approximately 233.33.

## Project files

| File | Purpose |
|---|---|
| `expense_tracker.py` | Main Expense Tracker application |
| `expenses.txt` | Expense values saved by the application |
| `README.md` | Project overview and run instructions |

## Python concepts practised

- Variables and accumulator initialization
- Input and numeric type conversion
- Mathematical operations
- `while` loops and sentinel values
- Conditional statements
- Exception handling with `try` / `except`
- Lists and `append()`
- `for` loops and `enumerate()`
- Writing text files

## Note about saved records

The application writes the expenses from the current run to `expenses.txt` using write mode (`"w"`). This replaces the file's previous contents when the program finishes. It does not currently load or append records from earlier runs.

## Learning context

This project was completed as a hands-on Python programming exercise focused on data input, validation, accumulation, and output.
