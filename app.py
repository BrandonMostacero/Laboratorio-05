from flask import Flask, jsonify, request
from markupsafe import escape
from db import get, post, put, delete

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

def validar_usuario(data):
    campos_obligatorios = ["nombre", "apellido", "edad", "email"]

    for campo in campos_obligatorios:
        if campo not in data:
            return f"Falta el campo: {campo}"

    if not isinstance(data["nombre"], str) or data["nombre"].strip() == "":
        return "El nombre debe ser un texto válido"

    if not isinstance(data["apellido"], str) or data["apellido"].strip() == "":
        return "El apellido debe ser un texto válido"

    if not isinstance(data["edad"], int) or data["edad"] <= 0:
        return "La edad debe ser un número entero mayor que 0"

    if not isinstance(data["email"], str) or "@" not in data["email"]:
        return "El email debe ser un correo válido"

    return None

@app.route("/")
def main():
    return jsonify({"mensaje": "API REST / Usuarios"})

@app.route("/users", methods=["GET"])
def users():
    return jsonify(get())

@app.route("/users", methods=["POST"])
def postUser():
    data = request.json
    if not data:
        return jsonify({"error": "No ha ingresado ningún dato"}), 400
    
    error = validar_usuario(data)
    if error:
        return jsonify({"error": error}), 400
    
    return jsonify(post(data)), 201

@app.route("/users/<id>", methods=["PUT"])
def putUser(id):
    data = request.json
    if not data:
        return jsonify({"error": "No ha ingresado ningún dato"}), 400
    
    error = validar_usuario(data)
    if error:
        return jsonify({"error": error}), 400
    
    return jsonify(put(id, data))

@app.route("/users/<id>", methods=["DELETE"])
def deleteUser(id):
    return jsonify(delete(id))

if __name__ == "__main__":
    app.run(debug=True)
