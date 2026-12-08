from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return '<a href="/acerca"Acercaaaaa</a>'

@app.route("/acerca")
def cerca():
    return "<h1>Seccion acerca<h1>"