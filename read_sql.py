import sqlite3

with open('query_2.sql', 'r') as file:
    sql = file.read()

with sqlite3.connect('university.db') as conn:
    cursor = conn.cursor()
    cursor.execute(sql)
    print(cursor.fetchall())