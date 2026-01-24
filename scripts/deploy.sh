#!/bin/bash
# Deployment script

set -e

ENVIRONMENT=${1:-dev}
CLUSTER_NAME="supply-chain-mlops-${ENVIRONMENT}"
REGION="us-east-1"

echo "Deploying to ${ENVIRONMENT} environment..."

# Initialize Terraform
echo "Initializing Terraform..."
cd terraform
terraform init -backend-config="key=supply-chain-mlops-${ENVIRONMENT}.tfstate"

# Plan and apply
echo "Planning infrastructure changes..."
terraform plan -var-file="environments/${ENVIRONMENT}.tfvars" -out=tfplan

echo "Applying infrastructure changes..."
terraform apply tfplan

# Get cluster info
echo "Getting cluster information..."
ENDPOINT=$(terraform output -raw eks_cluster_endpoint)
RDS_ENDPOINT=$(terraform output -raw rds_endpoint)

cd ..

# Configure kubectl
echo "Configuring kubectl..."
aws eks update-kubeconfig --region ${REGION} --name ${CLUSTER_NAME}

# Deploy Kubernetes manifests
echo "Deploying Kubernetes manifests..."
kubectl apply -f kubernetes/deployments/
kubectl apply -f kubernetes/services/

# Wait for deployment
echo "Waiting for deployment to be ready..."
kubectl rollout status deployment/supply-chain-api --timeout=5m

echo "Deployment complete!"
echo "API endpoint: $(kubectl get svc supply-chain-api-service -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')"
