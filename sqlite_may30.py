import sqlite3
with sqlite3.connect("practisedb.db") as connection:
    cursor = connection.cursor()
    print("practisedb database file created")
    
    query_table = "CREATE TABLE IF NOT EXISTS githubtable(id INTEGER PRIMARY KEY, name TEXT NOT NULL, gender TEXT NOT NULL, age INTEGER NOT NULL);"
    cursor.execute(query_table)
    connection.commit()
