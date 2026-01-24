# Terraform outputs

output "eks_cluster_name" {
  value       = module.eks.cluster_name
  description = "EKS cluster name"
}

output "eks_cluster_endpoint" {
  value       = module.eks.cluster_endpoint
  description = "EKS cluster API endpoint"
}

output "eks_cluster_security_group_id" {
  value       = module.eks.cluster_security_group_id
  description = "Security group ID of the cluster"
}

output "rds_db_instance_endpoint" {
  value       = module.rds.db_instance_endpoint
  description = "RDS database endpoint"
}

output "rds_db_instance_id" {
  value       = module.rds.db_instance_id
  description = "RDS database instance ID"
}

output "s3_bucket_name" {
  value       = module.s3.bucket_name
  description = "S3 bucket name"
}

output "s3_bucket_arn" {
  value       = module.s3.bucket_arn
  description = "S3 bucket ARN"
}
