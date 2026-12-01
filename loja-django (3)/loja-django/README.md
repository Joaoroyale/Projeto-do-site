# Adega do JP — Loja Virtual com Django

Projeto feito seguindo o manual "LTP1 - Criando uma Loja Virtual com Django".

## Como rodar (Windows / PowerShell)
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install "django>=5.2,<5.3"
    python manage.py migrate
    python manage.py runserver

Abra http://127.0.0.1:8000  — Painel: http://127.0.0.1:8000/admin
Usuário: admin  |  Senha: admin123 (senha só para estudo)

O banco (db.sqlite3) já vem com 4 produtos cadastrados.
Páginas extras de aulas anteriores (login-site, cadastro-produto etc.) foram mantidas em loja/templates/loja/.
