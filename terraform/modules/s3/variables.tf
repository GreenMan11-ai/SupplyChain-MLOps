# S3 Module - variables.tf

variable "bucket_name_prefix" {
  description = "Bucket name prefix"
  type        = string
}

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "enable_versioning" {
  description = "Enable bucket versioning"
  type        = bool
  default     = true
}

variable "enable_encryption" {
  description = "Enable bucket encryption"
  type        = bool
  default     = true
}
