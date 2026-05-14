from flask import Flask, request, make_response, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "12345"  

USUARIOS = {
    'admin': '123',
    'Mateus': '123'
}

@app.route("/nome/<nome>")
def salvar_nome(nome):
    resp = make_response(f"Nome {nome} salvo no cookie!")
    resp.set_cookie("nome_usuario", nome)
    return resp

@app.route("/")
def home():
    nome = request.cookies.get("nome_usuario")

    visitas = request.cookies.get("visitas")

    if visitas:
        visitas = int(visitas) + 1
    else:
        visitas = 1

    if nome:
        saudacao = f"Olá, {nome}!"
    else:
        saudacao = "Olá, visitante!"

    resp = make_response(f"""
        <h1>{saudacao}</h1>
        <p>Você visitou esta página {visitas} vezes.</p>
    """)

    resp.set_cookie("visitas", str(visitas))

    return resp

@app.route("/login", methods=["GET"])
def login_form():
    return """
        <form method="POST">
            Usuário: <input type="text" name="usuario"><br>
            Senha: <input type="password" name="senha"><br>
            <input type="submit" value="Entrar">
        </form>
    """

@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    if usuario in USUARIOS and USUARIOS[usuario] == senha:
        session["usuario"] = usuario
        return redirect(url_for("perfil"))
    else:
        return "Login inválido!"
    
@app.route("/perfil")
def perfil():
    if "usuario" not in session:
        return redirect(url_for("login_form"))

    usuario = session["usuario"]
    return f"<h1>Bem-vindo, {usuario}!</h1>"

@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login_form"))

if __name__ == "__main__":
    app.run(debug=True)