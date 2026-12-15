# YouLogiX

Plateforme intégrée de gestion logistique pour **YouExpress** (API REST FastAPI + PostgreSQL + Alembic + Chatbot IA).

## Stack technique

- **API**: FastAPI + Pydantic 2
- **ORM & BDD**: SQLAlchemy 2 + PostgreSQL (`psycopg`)
- **Migrations**: Alembic
- **Client HTTP**: `httpx` (intégration chatbot LLM)

## Structure du projet

```text
youlogix/
├── alembic/          # Migrations base de données
├── app/
│   ├── core/         # Configuration, BDD, logging, exceptions
│   ├── modules/      # Modules métier (à ajouter par fonctionnalité)
│   └── main.py       # Point d'entrée FastAPI
├── .env.example      # Variables d'environnement de référence
└── pyproject.toml
```

## Démarrage rapide

1. Activer l'environnement virtuel :
   ```powershell
   .venv\Scripts\activate
   ```
2. Vérifier `.env` (notamment `DATABASE_URL`).
3. Lancer le serveur de développement :
   ```powershell
   uvicorn app.main:app --reload
   ```
4. Ouvrir la documentation Swagger : http://127.0.0.1:8000/docs
