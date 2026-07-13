# Estúdio Marcos do Tempo

Aplicação local para organizar uma produção reproduzível e auditável de microdramas verticais. A primeira entrega contém API FastAPI, domínio SQLAlchemy, migrations MySQL, importação canônica, armazenamento seguro e fila persistida.

## Requisitos

- Python 3.12
- MySQL 8.x com InnoDB e `utf8mb4`

## Instalação no Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
```

Crie os bancos e um usuário sem privilégios globais usando `scripts/create_databases.sql`, ajuste o `.env` e execute:

```powershell
alembic upgrade head
studio seed projects/a_palavra_proibida
uvicorn app.main:app --reload
```

Endpoints: `GET /health`, `GET /health/database` e `POST /api/jobs`.

## Validação

```powershell
pytest
ruff check .
mypy app tests
```

Testes que exigem MySQL usam `DATABASE_TEST_URL` e são ignorados quando ela não está configurada.
