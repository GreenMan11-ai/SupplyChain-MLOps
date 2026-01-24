.PHONY: help install install-dev clean test lint format run-api run-airflow deploy-local deploy-staging deploy-prod

help:
	@echo "Supply Chain MLOps - Available Commands"
	@echo "========================================"
	@echo "make install          - Install production dependencies"
	@echo "make install-dev      - Install development dependencies"
	@echo "make clean            - Clean up temporary files"
	@echo "make test             - Run all tests"
	@echo "make test-unit        - Run unit tests"
	@echo "make test-integration - Run integration tests"
	@echo "make lint             - Run code linting"
	@echo "make format           - Format code"
	@echo "make run-api          - Run API server locally"
	@echo "make run-airflow      - Run Airflow scheduler"
	@echo "make generate-data    - Generate synthetic data"
	@echo "make train            - Train models"
	@echo "make deploy-local     - Deploy locally with Docker Compose"
	@echo "make deploy-staging   - Deploy to staging"
	@echo "make deploy-prod      - Deploy to production"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install -e ".[dev]"
	pre-commit install

clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	find . -type d -name '.pytest_cache' -delete
	find . -type d -name '.mypy_cache' -delete
	rm -rf build/ dist/ *.egg-info/

test:
	pytest tests/ -v --cov=src --cov-report=html

test-unit:
	pytest tests/unit/ -v

test-integration:
	pytest tests/integration/ -v

lint:
	flake8 src tests
	mypy src

format:
	black src tests
	isort src tests

run-api:
	uvicorn src.serving.api:app --host 0.0.0.0 --port 8000 --reload

run-airflow:
	airflow scheduler

generate-data:
	python scripts/generate_data.py --num-records 10000

train:
	python -m src.training.train

deploy-local:
	docker-compose -f docker/docker-compose.yml up -d

deploy-staging:
	./scripts/deploy.sh staging

deploy-prod:
	./scripts/deploy.sh production
