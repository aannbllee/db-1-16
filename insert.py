import sqlite3

conn = sqlite3.connect('playoffs.db')

cursor = conn.cursor()

query = """
    INSERT INTO playoffs(city,teams)
    VALUES
    ("Denver","Broncos"),
    ("New England","Patriots"),
    ("Houston","Texans"),
    ("Seattle","Seahawks"),
    ("Los Angeles","Rams"),
    ("San Francisco","49ers"),
    ("Chicago","Bears");

"""

cursor.execute(query)
conn.commit()
conn.close()