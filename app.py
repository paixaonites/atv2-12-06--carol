from flask import Flask, jsonify, request
import os

app = Flask(__name__)


@app.route("/usuarios")
def usuarios():
    lista = [
        {
            "nome": "João Silva",
            "email": "joao@email.com",
            "telefone": "(11) 99999-1111"
        },
        {
            "nome": "Maria Souza",
            "email": "maria@email.com",
            "telefone": "(11) 99999-2222"
        }
    ]

    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)