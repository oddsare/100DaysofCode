import sqlite3
import sys
from pathlib import Path

query_file = Path(sys.argv[1]).resolve()
if query_file.suffix.lower() != ".sql":
    sys.exit("Open your challenge's SQL file before running this task.")

database = query_file.with_suffix(".db")
if not database.exists():
    # Code Runner can save selected SQL in a temporary file.
    candidates = list(query_file.parent.glob("*.db"))
    if len(candidates) != 1:
        sys.exit("Open the SQL file next to its matching database.")
    database = candidates[0]

query = query_file.read_text(encoding="utf-8-sig")
try:
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as db:
        result = db.execute(query)
        if result.description is None:
            print("Write your query, save it, and run again.")
        else:
            print(*(column[0] for column in result.description), sep=" | ")
            for row in result:
                print(*row, sep=" | ")
except sqlite3.Error as error:
    sys.exit(f"SQL error: {error}")
