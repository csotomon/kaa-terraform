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

# Ejemplo básico de uso del módulo
module "website" {
  source = "../../modules/cloudfront-api-website"

  project_name = "ejemplo-basico"
  environment  = "dev"
  
  lambda_zip_path = "${path.root}/lambda.zip"
}

output "website_url" {
  value = module.website.cloudfront_url
}

output "api_url" {
  value = module.website.api_gateway_url
}
