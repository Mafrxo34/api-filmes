# API de Filmes

Projeto da disciplina Programação para Internet (UENP – Bandeirantes).
Tema: catálogo pessoal de filmes. O projeto tem uma API em Django (sem bibliotecas
extras) e uma página web que consome a API com `fetch`.

Cada filme tem: `titulo` (texto), `diretor` (texto), `ano` (número) e
`assistido` (verdadeiro/falso).

## Como rodar

1. python -m venv venv
2. venv\Scripts\activate  (Linux/macOS: `source venv/bin/activate`)
3. pip install -r requirements.txt
4. python manage.py migrate
5. python manage.py runserver

Depois acesse http://127.0.0.1:8000/ (página) ou http://127.0.0.1:8000/admin/ (admin).

## Admin

Usuário: admin
Senha: admin12345

## Dados de teste

O arquivo `db.sqlite3` foi enviado no repositório, já com 3 filmes cadastrados
(e o usuário admin acima). Não é necessário cadastrar nada para testar.

## Rotas da API

| Método | URL               | Descrição          | Respostas     |
|--------|-------------------|--------------------|---------------|
| GET    | /api/filmes/      | Lista os filmes    | 200           |
| POST   | /api/filmes/      | Cadastra um filme  | 201, 400      |
| GET    | /api/filmes/<id>/ | Busca um filme     | 200, 404      |
| PUT    | /api/filmes/<id>/ | Altera um filme    | 200, 400, 404 |
| DELETE | /api/filmes/<id>/ | Exclui um filme    | 204, 404      |

Campos obrigatórios no POST: `titulo`, `diretor` e `ano` (número).
Exemplo de corpo: `{"titulo": "Central do Brasil", "diretor": "Walter Salles", "ano": 1998}`

Respostas de erro são em JSON, por exemplo `{"erro": "Filme não encontrado."}`.
