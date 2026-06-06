import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",   # change this
        database="pharmacy_db"
    )