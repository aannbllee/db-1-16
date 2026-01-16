import sqlite3

conn = sqlite3.connect('playoffs.db')

cursor = conn.cursor()

query = """
create table if not exists playoffs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city STRING,
    teams STRING
);

"""

cursor.execute(query)
conn.commit()
conn.close()