import sqlite3

def conectar():
    return sqlite3.connect("myDB.db")

def crear_tabla():
    con = conectar()
    cursor = con.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            edad INTEGER NOT NULL,
            email TEXT NOT NULL
            )
        """)

    con.commit()
    con.close()

crear_tabla()

def post(data):
    con = conectar()
    cursor = con.cursor()

    cursor.execute("""
        INSERT INTO Usuarios (nombre,apellido,edad,email) VALUES (?,?,?,?)""",
        (data["nombre"],data["apellido"],data["edad"],data["email"]))
    
    con.commit()
    con.close()

    return {"mensaje":"Usuario creado correctamente"}

def get():
    con = conectar()
    cursor = con.cursor()

    cursor.execute("SELECT * FROM Usuarios")
    filas = cursor.fetchall()
    
    con.close()

    usuarios = []
    for fila in filas:
        usuarios.append({
            "id": fila[0],
            "nombre": fila[1],
            "apellido": fila[2],
            "edad": fila[3],
            "email": fila[4]
        })
    
    return usuarios

def put(id,data):
    con = conectar()
    cursor = con.cursor()

    cursor.execute("""
        UPDATE Usuarios SET nombre = ?, apellido = ?, edad = ?, email = ? WHERE id = ?""",
        (data["nombre"],data["apellido"],data["edad"],data["email"],id))
    
    con.commit()
    con.close()

    return {"mensaje":"Usuario actualizado correctamente"}

def delete(id):
    con = conectar()
    cursor = con.cursor()

    cursor.execute("""
        DELETE FROM Usuarios WHERE id = ?""",(id,))
    
    con.commit()
    con.close()

    return {"mensaje":"Usuario eliminado correctamente"}