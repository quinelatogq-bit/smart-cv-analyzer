# Smart CV Analyzer

Aplicação web desenvolvida com Python e Flask para análise inteligente de currículos, com autenticação JWT, persistência em SQLite e interface funcional para demonstração do fluxo completo.

## Visão geral

O sistema permite que usuários cadastrem currículos em texto, armazenem essas informações em banco de dados e recebam uma análise automática com score, habilidades identificadas, pontos fortes e melhorias sugeridas.

Este projeto foi desenvolvido com foco em backend, organização em camadas e aplicação de inteligência em um problema real de mercado.

## Funcionalidades

- Cadastro de usuários
- Login com autenticação JWT
- Rotas protegidas
- Cadastro de currículos em texto
- Listagem de currículos por usuário
- Análise inteligente de currículos
- Geração de score
- Identificação de habilidades, pontos fortes e melhorias
- Interface web funcional

## Tecnologias utilizadas

- Python 3
- Flask
- PyJWT
- SQLite
- HTML
- CSS

## Estrutura do projeto

```text
smart-cv-analyzer/
├── app.py
├── routes/
│   ├── _init_.py
│   ├── auth.py
│   └── curriculos.py
├── services/
│   ├── _init_.py
│   ├── db.py
│   ├── auth_service.py
│   ├── curriculo_service.py
│   └── analise_service.py
├── utils/
│   ├── _init_.py
│   └── auth.py
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── resultado.html
├── static/
│   └── style.css
├── README.md
└── .gitignore
