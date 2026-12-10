# Freelance Marketplace API

A REST API backend for a freelance marketplace, built with **FastAPI**, **PostgreSQL** and **SQLAlchemy**. Clients post jobs, freelancers send proposals, and once the work is done the client reviews the freelancer.

> **Status:** in active development. The database layer is done and the API layers are being built module by module. See the [Roadmap](#roadmap).

## Features

**Planned for the first version**

- **Authentication:** register, login (JWT), forgot password, and OTP verification (expired or already-used OTPs are rejected)
- **Role-based access:** two roles, `client` and `freelancer`, with endpoints guarded by role
- **Jobs:** clients create, update and delete jobs, and anyone can browse open jobs
- **Job lifecycle:** `open` -> `in_progress` -> `completed`
- **Proposals:** freelancers apply to a job (one proposal per freelancer per job), and the client accepts or rejects them
- **Reviews:** when a job is completed, its client leaves one review (rating 1 to 5) for the freelancer who did the work
- **Pagination** on list endpoints

## Tech stack

| Area | Tools |
| --- | --- |
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM and migrations | SQLAlchemy 2.0, Alembic |
| Auth | JWT, bcrypt |
| Validation | Pydantic |
| Testing | pytest, httpx |
| Containers | Docker, Docker Compose |

## Architecture

The project is organised by feature. Each module has its own router, service, repository, models and schemas.

```
app/
├── core/        # config, security, exceptions, logging
├── db/          # engine/session, Base and model registry
├── common/      # shared dependencies, pagination, response helpers
├── modules/
│   ├── auth/
│   ├── users/
│   ├── jobs/
│   ├── proposals/
│   └── reviews/
├── utils/       # email helpers
└── main.py
alembic/         # database migrations
tests/
```

Request flow: **router -> service -> repository -> database**.

- Routers handle HTTP only.
- Services hold the business rules, such as ownership checks and status transitions.
- Repositories hold the database queries.

## Database design

Four tables:

- `users`: email, hashed password and role (`client` or `freelancer`)
- `jobs`: owned by a client, with an optional assigned freelancer and a status
- `proposals`: a freelancer's application to a job, unique per `(job_id, user_id)`
- `reviews`: one per job, written by the job's client (`reviewer_id`) about the assigned freelancer (`reviewee_id`), with a rating from 1 to 5

## Getting started

**Prerequisites:** Python 3.13+ and PostgreSQL.

```bash
# 1. Clone and enter the project
git clone https://github.com/MuhammadSohaib-pro/freelance_marketplace-api.git
cd freelance_marketplace-api

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# then edit .env with your own values

# 5. Apply database migrations
alembic upgrade head

# 6. Run the server
uvicorn app.main:app --reload
```

Interactive API docs are then available at `http://localhost:8000/docs`.

### Environment variables

| Variable | Description |
| --- | --- |
| `DATABASE_URL` | PostgreSQL connection string, e.g. `postgresql+psycopg2://user:password@localhost:5432/dbname` |
| `SECRET_KEY` | Secret used to sign JWTs. Generate one with `python -c "import secrets; print(secrets.token_hex(32))"` |

## Roadmap

- [x] Project structure and layered architecture
- [x] Database session and SQLAlchemy models
- [ ] Alembic migrations
- [ ] Auth: register, login, JWT
- [ ] Auth: forgot password and OTP verification
- [ ] Users module
- [ ] Jobs module
- [ ] Proposals module
- [ ] Reviews module
- [ ] Test suite (pytest)
- [ ] Docker Compose setup
- [ ] Deployment

## Author

Built by [Muhammad Sohaib](https://github.com/MuhammadSohaib-pro) as a portfolio project while learning backend development with Python and FastAPI.
