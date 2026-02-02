from database.connection import databaseConnection

def getFruits(fruitname: str = None):
    conn = databaseConnection()
    cursor = conn.cursor(dictionary=True)

    if fruitname:
        query = "SELECT * FROM fruits WHERE name LIKE %s"
        cursor.execute(query, ('%' + fruitname + '%',))
    else:
        query = "SELECT * FROM fruits"
        cursor.execute(query)

    fruits = cursor.fetchall()
    cursor.close()
    conn.close()
    return fruits
