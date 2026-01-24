# Architecture

## Overview

The Supply Chain MLOps platform is built using a modern, scalable architecture designed for production machine learning systems.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Data Sources                            │
│  (Databases, APIs, Data Lakes, CSV Files)                   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  Data Pipeline (Airflow)                     │
│  (Ingestion → Preprocessing → Feature Engineering)          │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
    ┌────────┐  ┌────────┐  ┌────────┐
    │ Train  │  │ Test   │  │ Val    │
    │ 70%    │  │ 15%    │  │ 15%    │
    └────┬───┘  └────────┘  └────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│              Model Training Pipeline                         │
│  (LSTM, XGBoost, Prophet, RL, Isolation Forest)             │
│  + Hyperparameter Tuning (Optuna)                           │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│          Model Registry & Versioning (MLflow)               │
│  - Store model artifacts                                    │
│  - Track metrics and parameters                             │
│  - Manage model versions                                    │
└────────────────────┬────────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         ▼                       ▼
    ┌──────────┐          ┌───────────────┐
    │   API    │          │  Batch Jobs   │
    │ (FastAPI)│          │  (Kubernetes) │
    └──────────┘          └───────────────┘
         │                       │
         ├───────────┬───────────┤
         ▼           ▼           ▼
    ┌─────────────────────────────────────────────────┐
    │        Monitoring & Observability                │
    │  (Prometheus + Grafana + Drift Detection)       │
    └─────────────────────────────────────────────────┘
```

## Components

### 1. Data Layer
- **Data Ingestion**: Load data from multiple sources
- **Data Preprocessing**: Clean, normalize, and validate data
- **Feature Engineering**: Create ML-ready features
- **Synthetic Data Generation**: Generate test data

### 2. Model Training Layer
- Multiple model types (LSTM, Prophet, XGBoost, RL)
- Hyperparameter optimization using Optuna
- Model evaluation and comparison
- Training orchestration (Airflow DAGs)

### 3. Model Registry
- MLflow for model versioning and management
- Track metrics and hyperparameters
- Store model artifacts in S3

### 4. Serving Layer
- FastAPI for REST API
- Model loading and caching
- Request/response handling
- Batch prediction support

### 5. Monitoring & Observability
- Prometheus for metrics collection
- Grafana for visualization
- Data drift detection
- Model performance tracking
- System health monitoring

## Technology Stack

- **Python 3.10+**: Core programming language
- **FastAPI**: REST API framework
- **TensorFlow/Keras**: Deep learning
- **Scikit-learn**: ML algorithms
- **XGBoost**: Gradient boosting
- **Prophet**: Time series forecasting
- **Optuna**: Hyperparameter optimization
- **MLflow**: Model registry
- **Apache Airflow**: Workflow orchestration
- **Kubernetes**: Container orchestration
- **Docker**: Containerization
- **Terraform**: Infrastructure as Code
- **PostgreSQL**: Relational database
- **Redis**: Caching
- **Prometheus + Grafana**: Monitoring

## Deployment Strategies

### Development
- Local Docker Compose
- Single machine setup
- SQLite or local PostgreSQL

### Staging
- Kubernetes cluster on AWS EKS
- RDS PostgreSQL database
- Load balancing

### Production
- Multi-node Kubernetes cluster
- Auto-scaling enabled
- High availability setup
- Disaster recovery configuration
