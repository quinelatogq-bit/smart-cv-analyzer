from services.db import conectar


def criar_curriculo(titulo, conteudo, user_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO curriculos (titulo, conteudo, analise, score, user_id) VALUES (?, ?, ?, ?, ?)",
        (titulo, conteudo, "", 0, user_id)
    )

    conn.commit()
    curriculo_id = cursor.lastrowid
    conn.close()

    return {
        "id": curriculo_id,
        "titulo": titulo,
        "conteudo": conteudo,
        "analise": "",
        "score": 0,
        "user_id": user_id
    }


def listar_curriculos(user_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, titulo, conteudo, analise, score, user_id FROM curriculos WHERE user_id = ?",
        (user_id,)
    )

    resultados = cursor.fetchall()
    conn.close()

    curriculos = []
    for c in resultados:
        curriculos.append({
            "id": c[0],
            "titulo": c[1],
            "conteudo": c[2],
            "analise": c[3],
            "score": c[4],
            "user_id": c[5]
        })

    return curriculos


def buscar_curriculo(id, user_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, titulo, conteudo, analise, score, user_id FROM curriculos WHERE id = ? AND user_id = ?",
        (id, user_id)
    )

    c = cursor.fetchone()
    conn.close()

    if not c:
        return None

    return {
        "id": c[0],
        "titulo": c[1],
        "conteudo": c[2],
        "analise": c[3],
        "score": c[4],
        "user_id": c[5]
    }


def salvar_analise(curriculo_id, analise, score, user_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE curriculos SET analise = ?, score = ? WHERE id = ? AND user_id = ?",
        (analise, score, curriculo_id, user_id)
    )

    conn.commit()
    conn.close()
