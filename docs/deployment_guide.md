# Deployment Guide

## Prerequisites

- AWS Account with appropriate permissions
- Terraform 1.0+
- kubectl 1.24+
- Docker and Docker Compose
- Python 3.10+

## Local Development Setup

### 1. Clone and Setup

```bash
git clone <repository-url>
cd supply-chain-mlops
./scripts/setup_environment.sh
```

### 2. Start Local Environment

```bash
docker-compose -f docker/docker-compose.yml up -d
```

This starts:
- FastAPI server on port 8000
- PostgreSQL on port 5432
- Redis on port 6379
- MLflow on port 5000
- Prometheus on port 9090
- Grafana on port 3000

### 3. Verify Services

```bash
curl http://localhost:8000/health
```

## Staging Deployment

### 1. Prepare Configuration

```bash
# Create terraform variables file
cat > terraform/environments/staging.tfvars <<EOF
aws_region        = "us-east-1"
environment       = "staging"
cluster_name      = "supply-chain-mlops-staging"
db_instance_class = "db.t3.small"
EOF
```

### 2. Deploy Infrastructure

```bash
./scripts/deploy.sh staging
```

### 3. Deploy Services

```bash
kubectl apply -f kubernetes/deployments/
kubectl apply -f kubernetes/services/
```

### 4. Configure Monitoring

```bash
kubectl apply -f kubernetes/configmaps/
kubectl create secret generic grafana-secret \
  --from-literal=password=$(openssl rand -base64 32)
```

## Production Deployment

### 1. Pre-deployment Checklist

- [ ] All tests passing
- [ ] Security scan completed
- [ ] Load testing passed
- [ ] Disaster recovery plan in place
- [ ] Monitoring and alerting configured

### 2. Production Configuration

```bash
cat > terraform/environments/production.tfvars <<EOF
aws_region        = "us-east-1"
environment       = "production"
cluster_name      = "supply-chain-mlops-prod"
db_instance_class = "db.r5.large"
node_group_replicas = {
  primary = {
    desired_size = 5
    min_size     = 5
    max_size     = 20
  }
}
EOF
```

### 3. Deploy with Monitoring

```bash
./scripts/deploy.sh production
```

### 4. Post-deployment Validation

```bash
# Check cluster status
kubectl cluster-info
kubectl get nodes
kubectl get pods --all-namespaces

# Check service endpoints
kubectl get services

# Check logs
kubectl logs -f deployment/supply-chain-api
```

## Continuous Deployment

The repository uses GitHub Actions for CI/CD:

1. **Code Push** → Runs tests and linting
2. **Tests Pass** → Builds Docker images
3. **Main Branch** → Deploys to production automatically
4. **Pull Requests** → Deploy to staging for testing

## Troubleshooting

### Pod not starting
```bash
kubectl describe pod <pod-name>
kubectl logs <pod-name>
```

### Database connection issues
```bash
# Check database is running
kubectl get pods -l app=postgres

# Test connection
psql postgresql://user:password@postgres-service:5432/supply_chain
```

### Model serving issues
```bash
# Check model registry
aws s3 ls s3://supply-chain-mlops-dev/models/

# Check MLflow
curl http://mlflow-service:5000/
```

## Rollback Procedure

```bash
# Rollback to previous deployment
kubectl rollout undo deployment/supply-chain-api

# Check rollout status
kubectl rollout status deployment/supply-chain-api
```

## Monitoring Dashboards

- **Grafana**: http://your-cluster:3000
- **Prometheus**: http://your-cluster:9090
- **API Health**: http://your-cluster/health
