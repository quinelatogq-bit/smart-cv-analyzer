def analisar_curriculo(texto):
    texto_lower = texto.lower()

    habilidades = []
    score = 50
    pontos_fortes = []
    melhorias = []

    palavras_chave = {
        "python": 10,
        "flask": 10,
        "django": 10,
        "api": 8,
        "rest": 8,
        "jwt": 8,
        "sql": 10,
        "sqlite": 6,
        "postgresql": 10,
        "git": 6,
        "github": 6,
        "docker": 10,
        "html": 4,
        "css": 4,
        "javascript": 6
    }

    for palavra, valor in palavras_chave.items():
        if palavra in texto_lower:
            habilidades.append(palavra)
            score += valor

    if "projeto" in texto_lower or "projetos" in texto_lower:
        pontos_fortes.append("O currículo apresenta experiência prática em projetos.")
        score += 10
    else:
        melhorias.append("Seria interessante destacar projetos desenvolvidos.")

    if "api" in texto_lower or "backend" in texto_lower:
        pontos_fortes.append("Há indicação clara de foco em desenvolvimento backend.")
        score += 8
    else:
        melhorias.append("Pode ser útil destacar melhor sua área principal de atuação.")

    if "github" in texto_lower:
        pontos_fortes.append("A presença de GitHub reforça portfólio técnico.")
    else:
        melhorias.append("Adicionar GitHub pode fortalecer o currículo.")

    if len(texto.split()) < 40:
        melhorias.append("O conteúdo está muito curto; vale detalhar melhor experiências e tecnologias.")
        score -= 10

    if score > 100:
        score = 100

    resumo = gerar_resumo(habilidades, pontos_fortes, melhorias, score)

    return {
        "habilidades_identificadas": habilidades,
        "pontos_fortes": pontos_fortes,
        "melhorias": melhorias,
        "score": score,
        "resumo": resumo
    }


def gerar_resumo(habilidades, pontos_fortes, melhorias, score):
    habilidades_texto = ", ".join(habilidades) if habilidades else "nenhuma habilidade técnica clara identificada"

    resumo = (
        f"O currículo demonstra conhecimento em {habilidades_texto}. "
        f"O score geral estimado foi {score}/100. "
    )

    if pontos_fortes:
        resumo += "Pontos fortes identificados: " + "; ".join(pontos_fortes) + ". "

    if melhorias:
        resumo += "Melhorias sugeridas: " + "; ".join(melhorias) + "."

    return resumo
