# Terraform main configuration

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    bucket         = "supply-chain-mlops-terraform"
    key            = "terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "terraform-lock"
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "supply-chain-mlops"
      Environment = var.environment
      Terraform   = "true"
    }
  }
}

# EKS Cluster
module "eks" {
  source = "./modules/eks"

  cluster_name    = var.cluster_name
  cluster_version = var.kubernetes_version
  region          = var.aws_region
  environment     = var.environment

  node_groups = var.node_groups
}

# RDS Database
module "rds" {
  source = "./modules/rds"

  identifier     = var.db_identifier
  engine         = "postgres"
  engine_version = "14.7"
  instance_class = var.db_instance_class
  allocated_storage = var.db_allocated_storage
  
  db_name  = var.db_name
  username = var.db_username
  password = var.db_password
  
  skip_final_snapshot = var.environment != "production"
}

# S3 Buckets
module "s3" {
  source = "./modules/s3"

  bucket_name_prefix = "supply-chain-mlops"
  environment        = var.environment
  
  enable_versioning = true
  enable_encryption = true
}

# Outputs
output "eks_cluster_endpoint" {
  value       = module.eks.cluster_endpoint
  description = "EKS cluster endpoint"
}

output "rds_endpoint" {
  value       = module.rds.db_instance_endpoint
  description = "RDS database endpoint"
}

output "s3_bucket_name" {
  value       = module.s3.bucket_name
  description = "S3 bucket name"
}
