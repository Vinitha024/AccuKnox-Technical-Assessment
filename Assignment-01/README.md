# Assignment 01 — Python exercises

## Files

- `books.py` searches Open Library, validates returned records, stores them in SQLite, and displays the results.
- `student_api.py` serves a local student scores endpoint.
- `scores.py` calculates descriptive statistics from that endpoint and generates a chart.
- `import_users.py` imports CSV records into SQLite and skips invalid or duplicate rows.
- `users.csv` contains fictional sample users.

## Setup

Create a virtual environment outside the submission folders, activate it, and install:

```powershell
python -m pip install -r requirements.txt
```

Run the local API in one terminal:

```powershell
python student_api.py
```

Then run the score report in another terminal from this directory:

```powershell
python scores.py
```

Run the book search with an internet connection:

```powershell
python books.py
```

Run the CSV importer:

```powershell
python import_users.py
```

SQLite databases are generated in the working directory by the scripts. Keep generated database files out of version control. The book script requires access to Open Library. The score script expects the local API at port 8000.

Existing output charts are preserved under the repository's Evidence folder. They are previously generated artifacts. They are not represented as fresh execution screenshots.
