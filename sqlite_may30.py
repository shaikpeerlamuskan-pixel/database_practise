import sqlite3
with sqlite3.connect("practisedb.db") as connection:
    cursor = connection.cursor()
    print("practisedb database file created")
    
    #query_table = "CREATE TABLE IF NOT EXISTS githubtable(id INTEGER PRIMARY KEY, name TEXT NOT NULL, gender TEXT NOT NULL, age INTEGER NOT NULL);"
   # cursor.execute(query_table)
    #cursor.execute("DROP TABLE githubtable")
    
    query_table1 = "CREATE TABLE IF NOT EXISTS githubtable(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, gender TEXT NOT NULL, age INTEGER NOT NULL);"
    cursor.execute(query_table1)
    
    insert_query = "INSERT INTO githubtable(name,gender,age) VALUES (?,?,?);"
    insert_data = [("AAA","F",20),("BBB","M",30),("CCC","F",21)]
    cursor.executemany(insert_query,insert_data)
    connection.commit()

