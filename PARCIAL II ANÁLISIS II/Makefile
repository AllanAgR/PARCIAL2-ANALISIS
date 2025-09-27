# Makefile for Panadería Product Management System

.PHONY: help build up down logs test clean migrate seed

# Default target
help:
	@echo "Available commands:"
	@echo "  build     - Build Docker images"
	@echo "  up        - Start all services"
	@echo "  down      - Stop all services"
	@echo "  logs      - Show logs from all services"
	@echo "  test      - Run tests"
	@echo "  clean     - Clean up containers and volumes"
	@echo "  migrate   - Run database migrations"
	@echo "  seed      - Seed database with sample data"
	@echo "  dev       - Start development environment"
	@echo "  prod      - Start production environment"

# Build Docker images
build:
	docker-compose build

# Start all services
up:
	docker-compose up -d

# Stop all services
down:
	docker-compose down

# Show logs
logs:
	docker-compose logs -f

# Run tests
test:
	docker-compose exec api pytest tests/ -v

# Clean up containers and volumes
clean:
	docker-compose down -v --remove-orphans
	docker system prune -f

# Run database migrations
migrate:
	docker-compose exec api alembic upgrade head

# Seed database with sample data
seed:
	docker-compose exec api python -c "from app.seed_data import seed_database; seed_database()"

# Development environment
dev:
	docker-compose up -d db
	sleep 10
	docker-compose up api

# Production environment
prod:
	docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d

# Install dependencies locally
install:
	pip install -r requirements.txt

# Run tests locally
test-local:
	pytest tests/ -v

# Format code
format:
	black app/ tests/
	isort app/ tests/

# Lint code
lint:
	flake8 app/ tests/
	mypy app/

# Create migration
migration:
	docker-compose exec api alembic revision --autogenerate -m "$(MESSAGE)"

# Reset database
reset-db:
	docker-compose down
	docker volume rm panaderia_postgres_data 2>/dev/null || true
	docker-compose up -d db
	sleep 10
	docker-compose exec api alembic upgrade head
	docker-compose exec api python -c "from app.seed_data import seed_database; seed_database()"
