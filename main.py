from datetime import timedelta
from flask import Flask, redirect, render_template, request, session
from conexao import conectar

app = Flask(__name__)

app.secret_key = "wilson"
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=30)


def usuario_logado():
    return "usuario" in session


@app.route("/login", methods=["GET", "POST"])
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    usuario_input = request.form.get("Login")
    senha_input = request.form.get("Senha")

    conexao, cursor = conectar()
    try:
        cursor.execute(
            """
            SELECT login FROM usuario
            WHERE login = %s AND senha = %s;
            """,
            [usuario_input, senha_input],
        )
        usuario = cursor.fetchone()
    finally:
        cursor.close()
        conexao.close()

    if usuario:
        session["usuario"] = usuario["login"] if isinstance(usuario, dict) else usuario[0]
        session.permanent = True
        return redirect("/principal")

    return "USUARIO OU SENHA INCORRETA"


@app.route("/logoff")
def logoff():
    session.clear()
    return redirect("/login")


@app.route("/principal")
def principal():
    if not usuario_logado():
        return redirect("/login")
    return render_template("principal.html")


@app.route("/responsavel", methods=["GET", "POST"])
def responsavel():
    if not usuario_logado():
        return redirect("/login")

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        cpf = request.form.get("cpf", "").strip()

        conexao, cursor = conectar()
        try:
            cursor.execute(
                """
                INSERT INTO responsavel (cpf, nome)
                VALUES (%s, %s);
                """,
                [cpf, nome],
            )
            conexao.commit()
        finally:
            cursor.close()
            conexao.close()

        return redirect("/responsavel")

    busca = request.args.get("busca", "").strip()
    termo = f"%{busca}%" if busca else "%%"

    conexao, cursor = conectar()
    try:
        cursor.execute(
            """
            SELECT idresponsavel, nome, cpf
            FROM responsavel
            WHERE nome LIKE %s;
            """,
            [termo],
        )
        responsaveis = cursor.fetchall()
    finally:
        cursor.close()
        conexao.close()

    return render_template("responsavel.html", responsaveis=responsaveis, busca=busca)


@app.route("/excluir_responsavel/<idresponsavel>")
def excluir_responsavel(idresponsavel):
    if not usuario_logado():
        return redirect("/login")

    conexao, cursor = conectar()
    try:
        cursor.execute(
            """
            DELETE FROM responsavel
            WHERE idresponsavel = %s;
            """,
            [idresponsavel],
        )
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()

    return redirect("/responsavel")


@app.route("/alterar_responsavel", methods=["POST"])
def alterar_responsavel():
    if not usuario_logado():
        return redirect("/login")

    idresponsavel = request.form.get("idresponsavel")
    cpf = request.form.get("cpf")
    nome = request.form.get("nome")

    conexao, cursor = conectar()
    try:
        cursor.execute(
            """
            UPDATE responsavel
            SET cpf = %s,
                nome = %s
            WHERE idresponsavel = %s;
            """,
            [cpf, nome, idresponsavel],
        )
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()

    return redirect("/responsavel")


if __name__ == "__main__":
    app.run(debug=True)