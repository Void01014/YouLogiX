# YouLogiX — Plateforme Intégrée de Gestion Logistique

API REST centralisée pour **YouExpress** permettant de gérer les clients expéditeurs, destinataires, livreurs, zones de livraison, colis, historique complet des statuts et un chatbot de support client IA.

## Stack technique

- **API & Documentation** : FastAPI + OpenAPI / Swagger (`/docs`)
- **Validation** : Pydantic 2 + `pydantic-settings`
- **ORM & Base de données** : SQLAlchemy 2 + PostgreSQL (`psycopg`)
- **Migrations** : Alembic
- **Chatbot IA** : Client HTTP `httpx` consommant un LLM déployé via API REST compatible OpenAI / vLLM (`/v1/chat/completions`)

## Architecture

Architecture monolithique modulaire organisée par fonctionnalité (**Router → Service → Repository → Base de données**) avec mapping explicite (`mapper.py`) :

```text
youlogix/
├── alembic/                  # Migrations PostgreSQL
├── app/
│   ├── core/                 # Config (.env), DB, logging, exceptions globales
│   ├── modules/
│   │   ├── zones/            # Zones de livraison
│   │   ├── clients/          # Clients expéditeurs
│   │   ├── destinataires/    # Destinataires
│   │   ├── livreurs/         # Livreurs assignés aux zones
│   │   ├── colis/            # Colis + HistoriqueStatut automatique
│   │   └── chatbot/          # Support client IA (httpx)
│   └── main.py               # Point d'entrée FastAPI
├── .env.example              # Modèle de configuration
└── pyproject.toml
```

## Installation & Démarrage

1. **Cloner le dépôt et activer l'environnement virtuel :**
   ```powershell
   uv venv
   uv pip install -r pyproject.toml
   .\.venv\Scripts\activate
   ```

2. **Configurer les variables d'environnement :**
   ```powershell
   copy .env.example .env
   ```
   Ajuster `DATABASE_URL` et `LLM_API_URL` / `LLM_MODEL` dans `.env`.

3. **Lancer PostgreSQL (exemple Docker) et appliquer les migrations :**
   ```powershell
   docker run -d --name youlogix-db -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=youlogix -p 5433:5432 postgres:16
   .\.venv\Scripts\python.exe -m alembic upgrade head
   ```

4. **Démarrer le serveur FastAPI :**
   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
   ```

5. **Accéder à la documentation Swagger :**
   - Swagger UI : `http://127.0.0.1:8000/docs`
   - Healthcheck : `http://127.0.0.1:8000/health`

## Endpoints principaux

| Module | Endpoints | Fonctionnalités |
| :--- | :--- | :--- |
| **Zones** | `/zones` | CRUD, pagination, tri |
| **Clients** | `/clients` | CRUD, unicité email, pagination, tri |
| **Destinataires** | `/destinataires` | CRUD, unicité email, pagination, tri |
| **Livreurs** | `/livreurs` | CRUD, filtre par zone, pagination, tri |
| **Colis** | `/colis` | CRUD, recherche & filtres (`statut`, `id_zone`, `ville_destination`, `priorite`), assignation livreur (`PATCH /colis/{id}/assign`), changement de statut (`PATCH /colis/{id}/statut`), historique (`GET /colis/{id}/historique`) |
| **Chatbot** | `POST /chatbot/ask` | Support client IA (avec contexte colis optionnel via `colis_id`) |
