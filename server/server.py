from flask import Flask, render_template

server: Flask = Flask(__name__, None, "static", None, False, False, "../site")

@server.get("/")
def index() -> str:
    return render_template("index.html")

@server.get("/register")
def register() -> str:
    return render_template("register.html")

@server.post("/register")
def register_user() -> str:
    return render_template("register.html", message="Registrado!")

if(__name__ == "__main__"):
    server.run()