from services.db import conectar


def criar_usuario(username, password):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return {"id": user_id, "username": username}
    except:
        conn.close()
        return None


def autenticar(username, password):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return {"id": user[0], "username": user[1]}

    return None
