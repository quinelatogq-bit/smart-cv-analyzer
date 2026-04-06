# Smart CV Analyzer

Sistema web para análise inteligente de currículos, desenvolvido com Python e Flask, com foco em backend, autenticação, banco de dados SQLite e interface funcional para demonstração.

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
