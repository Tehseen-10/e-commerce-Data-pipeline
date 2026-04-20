import psycopg2

def connect_db():
    return psycopg2.connect(
        host="localhost",
        database="E-commerce",
        user="postgres",
        password="MTN@2009"
    )