1️⃣ Create Virtual Environment

cd backend
python -m venv venv

source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows

2️⃣ Install Dependencies

pip install -r requirements.txt

3️⃣ Run Database Migrations

alembic upgrade head

4️⃣ Start Backend Server

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000




🏗 Architecture & Design Decisions
Backend Architecture

FastAPI for async-ready, OpenAPI-native APIs

SQLAlchemy + Alembic for schema versioning

PostgreSQL chosen for relational integrity and indexing

Clear separation of:

Routers (HTTP layer)

Services (business logic)

Models (data layer)

Database Design

UUID primary keys for safe distribution

Fully normalized schema (3NF)

Many-to-many relationships via join tables

Derived table (movie_ratings_summary) for read performance

Soft deletes instead of hard deletes

Audit fields for traceability

Performance Strategy

All filtering handled at DB level

Explicit indexes for:

Filters

Joins

Aggregations

Partial indexes for hot paths

Index-driven filtering scales horizontally

Schema designed to support:

Caching (Redis)

Full-text search

Auth & RBAC (future)

Future Improvements (Intentionally Deferred) :

PostgreSQL triggers for rating aggregation

Redis caching for popular filters

Full-text search using tsvector

User accounts & favorites

These were intentionally deferred to keep scope focused while ensuring extensibility.
