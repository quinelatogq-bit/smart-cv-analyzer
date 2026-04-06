import jwt
import datetime
from functools import wraps
from flask import request, jsonify

SECRET_KEY = "chave_super_secreta_curriculos"


def gerar_token(user_id):
    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token


def verificar_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload["user_id"]
    except:
        return None


def login_required(func):
    @wraps(func)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization")

        if not token:
            return jsonify({"erro": "Token não fornecido"}), 401

        user_id = verificar_token(token)

        if not user_id:
            return jsonify({"erro": "Token inválido ou expirado"}), 401

        return func(user_id, *args, **kwargs)

    return decorated
