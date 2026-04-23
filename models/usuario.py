from db import conectar

def validar_usuario(username, password):
    conexion = conectar()
    cursor = conexion.cursor()

    query = "SELECT id FROM usuarios WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))

    resultado = cursor.fetchone()

    cursor.close()
    conexion.close()

    return resultado is not None