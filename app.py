from flask import Flask, jsonify, render_template, request, redirect, session
from routes.auth import auth_bp
from routes.curriculos import curriculos_bp
from services.db import criar_tabelas
from services.auth_service import criar_usuario, autenticar
from services.curriculo_service import criar_curriculo, listar_curriculos, buscar_curriculo
from services.analise_service import analisar_curriculo
from services.curriculo_service import salvar_analise

app = Flask(__name__)
app.secret_key = "chave_web_curriculos"

app.register_blueprint(auth_bp)
app.register_blueprint(curriculos_bp)
criar_tabelas()


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/login-page", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = autenticar(username, password)

        if not user:
            return render_template("login.html", erro="Credenciais inválidas")

        session["user_id"] = user["id"]
        return redirect("/dashboard")

    return render_template("login.html")


@app.route("/register-page", methods=["GET", "POST"])
def register_page():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = criar_usuario(username, password)

        if not user:
            return render_template("register.html", erro="Usuário já existe ou não pôde ser criado")

        return render_template("register.html", sucesso="Usuário criado com sucesso")

    return render_template("register.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    user_id = session.get("user_id")

    if not user_id:
        return redirect("/login-page")

    if request.method == "POST":
        titulo = request.form.get("titulo")
        conteudo = request.form.get("conteudo")

        if not titulo or not conteudo:
            curriculos = listar_curriculos(user_id)
            return render_template("dashboard.html", curriculos=curriculos, erro="Título e conteúdo são obrigatórios")

        curriculo = criar_curriculo(titulo, conteudo, user_id)
        resultado = analisar_curriculo(curriculo["conteudo"])
        salvar_analise(curriculo["id"], resultado["resumo"], resultado["score"], user_id)

        return redirect(f"/resultado/{curriculo['id']}")

    curriculos = listar_curriculos(user_id)
    return render_template("dashboard.html", curriculos=curriculos)


@app.route("/resultado/<int:id>")
def resultado(id):
    user_id = session.get("user_id")

    if not user_id:
        return redirect("/login-page")

    curriculo = buscar_curriculo(id, user_id)

    if not curriculo:
        return redirect("/dashboard")

    return render_template(
        "resultado.html",
        curriculo=curriculo,
        score=curriculo["score"],
        resumo=curriculo["analise"]
    )


if __name__ == "__main__":
    app.run(debug=True)
