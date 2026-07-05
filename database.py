import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",  
    database="student_management"
)

cursor = conn.cursor()