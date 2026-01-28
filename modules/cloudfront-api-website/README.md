# Módulo CloudFront API Website

Módulo de Terraform reutilizable para desplegar un website estático con CloudFront, API Gateway y Lambda.

## Características

- CloudFront distribution con múltiples orígenes
- S3 bucket privado para contenido estático
- API Gateway HTTP con integración Lambda
- Lambda function configurable
- Origin Access Control (OAC) para seguridad S3
- CORS configurado en API Gateway

## Uso

```hcl
module "website" {
  source = "./modules/cloudfront-api-website"

  project_name = "mi-proyecto"
  environment  = "prod"
  aws_region   = "us-east-1"
  
  lambda_runtime = "nodejs20.x"
  lambda_handler = "index.handler"
  lambda_zip_path = "${path.root}/lambda.zip"
  
  lambda_environment_variables = {
    API_KEY = "mi-api-key"
    DEBUG   = "true"
  }
}
```

## Variables de Entrada

| Variable | Descripción | Tipo | Default | Requerido |
|----------|-------------|------|---------|-----------|
| `project_name` | Nombre del proyecto | `string` | `"my-website"` | No |
| `environment` | Ambiente (dev, staging, prod) | `string` | `"dev"` | No |
| `aws_region` | Región de AWS | `string` | `"us-east-1"` | No |
| `lambda_runtime` | Runtime de Lambda | `string` | `"nodejs20.x"` | No |
| `lambda_handler` | Handler de Lambda | `string` | `"index.handler"` | No |
| `lambda_zip_path` | Path al archivo ZIP de Lambda | `string` | `"lambda.zip"` | No |
| `lambda_environment_variables` | Variables de entorno para Lambda | `map(string)` | `{}` | No |
| `cloudfront_price_class` | Clase de precio de CloudFront | `string` | `"PriceClass_100"` | No |
| `api_cors_allow_origins` | Orígenes permitidos para CORS | `list(string)` | `["*"]` | No |

## Outputs

| Output | Descripción |
|--------|-------------|
| `cloudfront_url` | URL de CloudFront |
| `cloudfront_distribution_id` | ID de la distribución CloudFront |
| `api_gateway_url` | URL del API Gateway |
| `api_gateway_id` | ID del API Gateway |
| `s3_bucket_name` | Nombre del bucket S3 |
| `s3_bucket_arn` | ARN del bucket S3 |
| `lambda_function_name` | Nombre de la función Lambda |
| `lambda_function_arn` | ARN de la función Lambda |

## Ejemplo Completo

```hcl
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

module "website" {
  source = "./modules/cloudfront-api-website"

  project_name = "mi-app"
  environment  = "production"
  
  lambda_zip_path = "${path.root}/dist/lambda.zip"
  
  lambda_environment_variables = {
    DATABASE_URL = var.database_url
    API_KEY      = var.api_key
  }
  
  cloudfront_price_class = "PriceClass_All"
  
  api_cors_allow_origins = [
    "https://midominio.com",
    "https://www.midominio.com"
  ]
}

output "website_url" {
  value = module.website.cloudfront_url
}
```
