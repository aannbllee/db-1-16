import sqlite3

conn = sqlite3.connect('playoffs.db')

cursor = conn.cursor()

query = """
    SELECT *
    FROM playoffs;
"""

cursor.execute(query)
results = cursor.fetchall()
conn.close()

print(results)