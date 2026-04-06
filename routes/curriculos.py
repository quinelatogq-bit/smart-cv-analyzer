from flask import Blueprint, request, jsonify
from utils.auth import login_required
from services.curriculo_service import (
    criar_curriculo,
    listar_curriculos,
    buscar_curriculo,
    salvar_analise
)
from services.analise_service import analisar_curriculo

curriculos_bp = Blueprint("curriculos", __name__)


@curriculos_bp.route("/curriculos", methods=["POST"])
@login_required
def criar(user_id):
    data = request.get_json()

    if not data:
        return jsonify({"erro": "Dados não enviados"}), 400

    titulo = data.get("titulo")
    conteudo = data.get("conteudo")

    if not titulo or not conteudo:
        return jsonify({"erro": "Título e conteúdo são obrigatórios"}), 400

    curriculo = criar_curriculo(titulo, conteudo, user_id)
    return jsonify(curriculo), 201


@curriculos_bp.route("/curriculos", methods=["GET"])
@login_required
def listar(user_id):
    curriculos = listar_curriculos(user_id)
    return jsonify(curriculos)


@curriculos_bp.route("/curriculos/<int:id>/analisar", methods=["POST"])
@login_required
def analisar(user_id, id):
    curriculo = buscar_curriculo(id, user_id)

    if not curriculo:
        return jsonify({"erro": "Currículo não encontrado"}), 404

    resultado = analisar_curriculo(curriculo["conteudo"])
    salvar_analise(id, resultado["resumo"], resultado["score"], user_id)

    return jsonify(resultado)
