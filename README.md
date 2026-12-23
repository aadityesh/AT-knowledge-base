# TeamBoard – B2B Knowledge Base API

Django + DRF backend for TeamBoard. Companies register to get an API key and a JWT, search the knowledge base, and every search is logged for the admin usage dashboard.

## Stack

- Python 3.13, Django 6.1, Django REST Framework
- SimpleJWT for auth
- PostgreSQL 16 (Docker) + pgAdmin

## Project layout

```text
accounts/   Company model, post_save signal, register + login
kb/         KBEntry, QueryLog, KB search, usage summary, IsAdminUser permission
config/     settings and root urls
postman/    Postman collection
```

## Setup

### 1. Environment

```bash
cp .env.example .env
```

Fill in `DJANGO_SECRET_KEY`, `POSTGRES_PASSWORD` and `PGADMIN_PASSWORD`. Settings read every credential from `.env`. None are hardcoded.

### 2. Database

```bash
docker compose up -d
```

This starts:

- Postgres on `localhost:5432`
- pgAdmin on <http://localhost:5050>. Log in with `PGADMIN_EMAIL` / `PGADMIN_PASSWORD`, then add a server with host `db`, port `5432` and the Postgres user/password from `.env`.

### 3. Install dependencies

With pip:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Or with uv: `uv sync`

### 4. Migrations

```bash
python manage.py migrate
```

### 5. Seed the knowledge base

```bash
python manage.py seed_kb
```

Loads 14 Q&A entries across all categories. Running it again won't create duplicates.

### 6. Run the server

```bash
python manage.py runserver
```

API is served at <http://127.0.0.1:8000>.

## Endpoints

| Method | Path | Auth |
| ------ | ---- | ---- |
| POST | `/api/auth/register/` | public |
| POST | `/api/auth/login/` | public |
| POST | `/api/kb/query/` | `Authorization: Bearer <token>` |
| GET | `/api/admin/usage-summary/` | Bearer token, admin role only |

### Register

```json
POST /api/auth/register/
{
  "username": "acmecorp",
  "password": "securepass123",
  "company_name": "Acme Corp",
  "email": "dev@acmecorp.com"
}
```

Returns `201` with `username`, `company_name`, `api_key` and `access`. The Company row and API key are created by a `post_save` signal on `User` (`accounts/signals.py`). New companies always get the `client` role.

### Login

```json
POST /api/auth/login/
{ "username": "acmecorp", "password": "securepass123" }
```

Returns `200` with `access`, `company_name` and `api_key`, or `401` for bad credentials.

### Query the knowledge base

```json
POST /api/kb/query/
{ "search": "select_related" }
```

Does a case-insensitive match on question and answer. The search and the `QueryLog` insert run in one transaction. Searches with no matches return `count: 0` and are still logged.

### Usage summary

`GET /api/admin/usage-summary/` returns `total_queries`, `active_companies` and the top 5 `top_search_terms`. Client accounts get `403`.

## Making an admin

There is no API for setting a role. Change it in the database, then log in again:

```sql
UPDATE accounts_company
SET role = 'admin'
WHERE user_id = (SELECT id FROM auth_user WHERE username = 'platformadmin');
```

You can run this in pgAdmin, or with `docker compose exec db psql -U <user> -d <db>`.

## Postman

Import `postman/TeamBoard.postman_collection.json`. Run the requests in order.

- Request 01 registers a new username each run, and the other requests reuse the token it saves.
- Requests 10a/10b log in as the user set in the `admin_username` and `admin_password` collection variables. Register that user and promote it with the SQL above first.
- Scenario 11: after requests 06 and 07, open the `kb_querylog` table in pgAdmin to see the rows.
