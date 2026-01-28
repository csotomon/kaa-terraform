terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Ejemplo avanzado con múltiples ambientes
module "website_dev" {
  source = "../../modules/cloudfront-api-website"

  project_name = "mi-app"
  environment  = "dev"
  
  lambda_zip_path  = "${path.root}/lambda.zip"
  lambda_runtime   = "nodejs20.x"
  lambda_memory_size = 256
  lambda_timeout   = 30
  
  lambda_environment_variables = {
    DATABASE_URL = "https://dev-db.example.com"
    API_KEY      = var.dev_api_key
    LOG_LEVEL    = "debug"
  }
  
  cloudfront_price_class = "PriceClass_100"
  
  api_cors_allow_origins = ["*"]
  
  tags = {
    Owner       = "DevOps Team"
    Cost        = "Development"
    Compliance  = "None"
  }
}

module "website_prod" {
  source = "../../modules/cloudfront-api-website"

  project_name = "mi-app"
  environment  = "prod"
  
  lambda_zip_path  = "${path.root}/lambda.zip"
  lambda_runtime   = "nodejs20.x"
  lambda_memory_size = 512
  lambda_timeout   = 60
  
  lambda_environment_variables = {
    DATABASE_URL = "https://prod-db.example.com"
    API_KEY      = var.prod_api_key
    LOG_LEVEL    = "error"
  }
  
  cloudfront_price_class = "PriceClass_All"
  
  api_cors_allow_origins = [
    "https://midominio.com",
    "https://www.midominio.com"
  ]
  
  tags = {
    Owner       = "DevOps Team"
    Cost        = "Production"
    Compliance  = "SOC2"
  }
}

variable "dev_api_key" {
  description = "API Key para desarrollo"
  type        = string
  sensitive   = true
}

variable "prod_api_key" {
  description = "API Key para producción"
  type        = string
  sensitive   = true
}

output "dev_website_url" {
  value = module.website_dev.cloudfront_url
}

output "prod_website_url" {
  value = module.website_prod.cloudfront_url
}
