# PostgreSQL Configuration

This project supports both SQLite and PostgreSQL.

## Local Development

By default, the backend uses SQLite:

DATABASE_URL=sqlite:///./health_insights.db

SQLite is simple and useful for local development.

## PostgreSQL with Docker

A PostgreSQL configuration is provided through:

docker-compose.postgres.yml

To run the backend with PostgreSQL:

docker compose -f docker-compose.yml -f docker-compose.postgres.yml up --build

Backend URL:

http://127.0.0.1:8000

Swagger docs:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

## PostgreSQL Connection String

The Docker PostgreSQL connection string is:

postgresql://health_user:health_password@postgres:5432/health_insights

## Why PostgreSQL?

PostgreSQL is more suitable for production than SQLite because it supports:

- Better concurrency
- Production-grade reliability
- Cloud deployment
- Strong relational database features
- Easier scaling for real applications

## Notes

The current application still supports SQLite for simple local development.

PostgreSQL support makes the project more deployment-ready and closer to real-world backend systems.
