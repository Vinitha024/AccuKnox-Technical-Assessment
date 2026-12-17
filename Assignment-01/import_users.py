import csv
import sqlite3

db = sqlite3.connect("users.db")
db.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT UNIQUE)")

with open("users.csv", newline="", encoding="utf-8-sig") as file:
    for row in csv.DictReader(file):
        name = (row["name"] or "").strip()
        email = (row["email"] or "").strip().lower()

        if not name or "@" not in email or "." not in email:
            print("Invalid, not saved:", name, email)
            continue

        result = db.execute("INSERT OR IGNORE INTO users VALUES (?, ?)", (name, email))
        if result.rowcount == 1:
            print("Saved:", name, email)
        else:
            print("Duplicate, skipped:", name, email)

db.commit()

print("\nUsers in the database:")
for name, email in db.execute("SELECT name, email FROM users"):
    print(name, "|", email)

db.close()