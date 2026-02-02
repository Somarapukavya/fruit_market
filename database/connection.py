import mysql.connector as SQLC

def databaseConnection():
    connection = SQLC.connect(
        host='localhost',
        user='root',
        password='Mysql',
        database='fruitmarket'
    )
    return connection
