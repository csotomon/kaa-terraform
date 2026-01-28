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
  region = var.aws_region
}

# Uso del módulo
module "website" {
  source = "./modules/cloudfront-api-website"

  project_name = var.project_name
  environment  = var.environment
  aws_region   = var.aws_region
  
  lambda_runtime  = "nodejs20.x"
  lambda_handler  = "index.handler"
  lambda_zip_path = "${path.root}/lambda.zip"
  
  lambda_environment_variables = {
    LOG_LEVEL = "info"
  }
  
  cloudfront_price_class = "PriceClass_100"
  
  api_cors_allow_origins = ["*"]
  
  tags = {
    Owner = "DevOps Team"
    Cost  = "Development"
  }
}
