import sqlite3
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent
query_file = Path(sys.argv[1]) if len(sys.argv) > 1 else folder / "silent_stations.sql"
query = query_file.read_text(encoding="utf-8-sig")
database = (folder / "silent_stations.db").as_uri()

with sqlite3.connect(database + "?mode=ro", uri=True) as connection:
    if not any(line.strip() and not line.lstrip().startswith("--") for line in query.splitlines()):
        print(f"Write your query in {query_file.name} and save it first.")
    else:
        try:
            result = connection.execute(query)
            print(*(column[0] for column in result.description), sep=" | ")
            for row in result:
                print(*row, sep=" | ")
        except sqlite3.Error as error:
            print("SQL error", error)
