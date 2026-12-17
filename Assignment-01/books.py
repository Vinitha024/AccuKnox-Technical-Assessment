
import sqlite3
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


API_URL = "https://openlibrary.org/search.json"

OUTPUT = Path(__file__).resolve().parent / "output"
OUTPUT.mkdir(exist_ok=True)

DATABASE = OUTPUT / "books.db"


def fetch_books(topic, limit):

    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    params = {
        "q": topic,
        "limit": limit,
        "fields": "key,title,author_name,first_publish_year"
    }

    with requests.Session() as session:

        session.mount(
            "https://",
            HTTPAdapter(max_retries=retry)
        )

        response = session.get(
            API_URL,
            params=params,
            timeout=(5, 20)
        )

        response.raise_for_status()

        records = response.json().get("docs")

        if not isinstance(records, list):
            raise ValueError("Unexpected API response")

        return records


def initialize_database(connection):

    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id TEXT PRIMARY KEY NOT NULL,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER,
            search_topic TEXT NOT NULL,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE INDEX IF NOT EXISTS idx_book_title
        ON books(title)
    """)


def clean_books(records, topic):

    cleaned = []

    for book in records:

        if not isinstance(book, dict):
            continue

        book_id = book.get("key")
        title = book.get("title")

        if not book_id or not title:
            continue

        authors = book.get("author_name") or []

        author = ", ".join(
            str(name) for name in authors
        ) or "Unknown"

        year = book.get("first_publish_year")

        if not isinstance(year, int):
            year = None

        cleaned.append((
            book_id,
            title.strip(),
            author,
            year,
            topic
        ))

    return cleaned


def save_books(connection, books):

    connection.executemany("""
        INSERT INTO books (
            book_id,
            title,
            author,
            publication_year,
            search_topic
        )
        VALUES (?, ?, ?, ?, ?)

        ON CONFLICT(book_id) DO UPDATE SET
            title = excluded.title,
            author = excluded.author,
            publication_year = excluded.publication_year,
            search_topic = excluded.search_topic,
            updated_at = CURRENT_TIMESTAMP
    """, books)


def display_books(connection, books):

    print("\n" + "=" * 95)
    print("BOOK CATALOG - CURRENT SEARCH")
    print("=" * 95)

    print(f"{'TITLE':45} {'AUTHOR':35} {'YEAR':>8}")
    print("-" * 95)

    for book_id in dict.fromkeys(book[0] for book in books):

        row = connection.execute("""
            SELECT title, author, publication_year
            FROM books
            WHERE book_id = ?
        """, (book_id,)).fetchone()

        if row:

            title, author, year = row

            print(
                f"{title[:45]:45} "
                f"{author[:35]:35} "
                f"{str(year or 'N/A'):>8}"
            )

    total = connection.execute(
        "SELECT COUNT(*) FROM books"
    ).fetchone()[0]

    print("-" * 95)
    print("Total books in database:", total)
    print("Database location:", DATABASE)


def main():

    print("\nINTELLIGENT BOOK CATALOG")

    topic = input("Enter book topic: ").strip() or "python"

    try:

        limit = int(
            input("Number of books [1-50]: ").strip() or "20"
        )

        if not 1 <= limit <= 50:
            raise ValueError("Limit must be between 1 and 50")

        records = fetch_books(topic, limit)

        books = clean_books(records, topic)

        connection = sqlite3.connect(DATABASE)

        try:

            with connection:
                initialize_database(connection)
                save_books(connection, books)

            display_books(connection, books)

        finally:
            connection.close()

        print("\nAPI records received:", len(records))
        print("Valid records processed:", len(books))
        print("Invalid records skipped:", len(records) - len(books))

    except (requests.RequestException, sqlite3.Error, ValueError) as error:

        print("Operation failed:", error)


if __name__ == "__main__":
    main()
