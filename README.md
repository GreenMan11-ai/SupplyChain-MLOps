# Supply Chain MLOps

An end-to-end machine learning operations platform for supply chain demand forecasting and inventory optimization.

## Features

- **Demand Forecasting**: LSTM, Prophet, and XGBoost models
- **Inventory Optimization**: Reinforcement Learning based optimization
- **Anomaly Detection**: Isolation Forest and Autoencoder approaches
- **Data Pipeline**: Automated ingestion and preprocessing with Apache Airflow
- **Model Registry**: MLflow for versioning and tracking
- **REST API**: FastAPI service for predictions
- **Monitoring**: Prometheus + Grafana stack
- **Infrastructure as Code**: Terraform for AWS deployment
- **Kubernetes**: Container orchestration with EKS
- **CI/CD**: GitHub Actions workflows

## Quick Start

### Prerequisites
- Python 3.10+
- Docker and Docker Compose
- Git

### Local Development

```bash
# Clone repository
git clone <repository-url>
cd supply-chain-mlops

# Setup environment
./scripts/setup_environment.sh

# Start services
docker-compose -f docker/docker-compose.yml up -d

# Check health
curl http://localhost:8000/health
```

### Access Services
- API: http://localhost:8000
- MLflow: http://localhost:5000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)

## Project Structure

```
supply-chain-mlops/
├── src/                    # Source code
│   ├── data/              # Data processing modules
│   ├── models/            # ML models
│   ├── training/          # Training orchestration
│   ├── serving/           # API and predictions
│   ├── monitoring/        # Monitoring and drift detection
│   └── utils/             # Utilities
├── airflow/               # Apache Airflow DAGs
├── kubernetes/            # Kubernetes manifests
├── docker/                # Docker configurations
├── terraform/             # Infrastructure as Code
├── configs/               # Configuration files
├── scripts/               # Utility scripts
├── tests/                 # Test suites
├── notebooks/             # Jupyter notebooks
└── docs/                  # Documentation
```

## API Endpoints

- `GET /health` - Health check
- `POST /predict` - Single prediction
- `POST /batch-predict` - Batch predictions
- `GET /models` - List available models
- `GET /metrics` - Prometheus metrics

## Training Models

```bash
# Generate synthetic data
python scripts/generate_data.py --num-records 10000

# Train models
python -m src.training.train

# Run tests
pytest tests/ -v
```

## Deployment

### Development
```bash
docker-compose -f docker/docker-compose.yml up -d
```

### Staging/Production
```bash
./scripts/deploy.sh staging
# or
./scripts/deploy.sh production
```

## Documentation

- [Architecture](docs/architecture.md)
- [API Documentation](docs/api_documentation.md)
- [Deployment Guide](docs/deployment_guide.md)
- [Model Cards](docs/model_cards/)

## Contributing

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Commit changes (`git commit -m 'Add amazing feature'`)
3. Push to branch (`git push origin feature/amazing-feature`)
4. Open a Pull Request

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## Support

For issues and questions, please open an issue on GitHub or contact the team.
