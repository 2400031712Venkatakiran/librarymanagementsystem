# Library Management Exercise

A Python command-line application modelling books, members, and loan records.

## Features

- Register books and members.
- Issue a book to a member.
- Extend a loan period.
- Return a book.
- Display loan-related fine calculations.

## Technologies

- Python 3
- Object-oriented programming
- Dictionaries and in-memory collections

## Project structure

```text
.
├── library.py
└── README.md
```

## Run

```bash
python library.py
```

Use the terminal menu to manage books, members, and loans.

## Current limitations

Data is not persisted after exit. The current fine calculation is a basic exercise and should be reviewed for negative fines, missing records, and business-rule correctness before it is used beyond learning.

## Possible improvements

- Validate book and member IDs.
- Prevent issuing an already-issued book.
- Calculate fines only after the grace period.
- Persist records and add automated tests.

## Learning outcomes

Class relationships, dictionaries, object composition, and modelling a simple library workflow.