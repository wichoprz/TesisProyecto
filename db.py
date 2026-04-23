import psycopg2

def conectar():
    return psycopg2.connect(
        host="localhost",
        user="postgres",       # usuario por defecto
        password="------",  #contraseña al iniciar en postgres
        database="farmacia",
        port="5432"
    )