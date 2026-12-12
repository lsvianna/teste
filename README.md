# FinApp

Aplicativo Flask mínimo com tema financeiro, criado como demonstração.

## Telas

- `/` – landing page estática
- `/login` – tela de login (usuário de demonstração: `demo@finapp.com` / `demo123`)
- `/dashboard` – dashboard com barra lateral (exige login; dados fixos de exemplo)
- `/logout` – encerra a sessão

## Estrutura

```
app.py            # rotas e lógica
templates/        # landing, login e dashboard
static/style.css  # estilos
Dockerfile        # imagem para deploy
requirements.txt  # dependências (flask, gunicorn)
```

## Executar localmente

```
pip install -r requirements.txt
python app.py
```

Abra http://127.0.0.1:5000.

## Executar com Docker

```
docker build -t finapp .
docker run -p 3000:3000 -e SECRET_KEY=troque-por-um-valor-longo finapp
```

Abra http://localhost:3000.

## Deploy no Coolify

1. **New Resource → Public Repository** com este repositório e a branch `main`.
2. **Build Pack**: Dockerfile.
3. **Port**: `3000`.
4. **Environment Variables**: defina `SECRET_KEY` com um valor aleatório longo.
5. Configure o domínio, faça o deploy e ative o **Auto Deploy** para publicar a cada push.

## Observações

- Sem `SECRET_KEY` o app usa um valor de desenvolvimento. Sempre defina a variável em produção.
- Interface responsiva: no celular a barra lateral vira um menu ☰.
- Login e dados são fictícios; não há banco de dados.
