def select_all(cursor):
    SQL_QUERY = "SELECT * FROM myTable;"
    cursor.execute(SQL_QUERY)

    records = cursor.fetchall()
    for row in records:
        print(row)
