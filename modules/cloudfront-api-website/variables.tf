variable "aws_region" {
  description = "Región de AWS"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Nombre del proyecto (usado para nombrar recursos)"
  type        = string
  default     = "my-website"
}

variable "environment" {
  description = "Ambiente (dev, staging, prod)"
  type        = string
  default     = "dev"
}

variable "lambda_runtime" {
  description = "Runtime de la función Lambda"
  type        = string
  default     = "nodejs20.x"
}

variable "lambda_handler" {
  description = "Handler de la función Lambda"
  type        = string
  default     = "index.handler"
}

variable "lambda_zip_path" {
  description = "Path al archivo ZIP de la función Lambda"
  type        = string
  default     = "lambda.zip"
}

variable "lambda_environment_variables" {
  description = "Variables de entorno para la función Lambda"
  type        = map(string)
  default     = {}
}

variable "lambda_memory_size" {
  description = "Memoria asignada a la función Lambda (MB)"
  type        = number
  default     = 128
}

variable "lambda_timeout" {
  description = "Timeout de la función Lambda (segundos)"
  type        = number
  default     = 30
}

variable "cloudfront_price_class" {
  description = "Clase de precio de CloudFront (PriceClass_100, PriceClass_200, PriceClass_All)"
  type        = string
  default     = "PriceClass_100"
}

variable "api_cors_allow_origins" {
  description = "Lista de orígenes permitidos para CORS en API Gateway"
  type        = list(string)
  default     = ["*"]
}

variable "api_cors_allow_methods" {
  description = "Lista de métodos HTTP permitidos para CORS"
  type        = list(string)
  default     = ["GET", "POST", "OPTIONS"]
}

variable "api_cors_allow_headers" {
  description = "Lista de headers permitidos para CORS"
  type        = list(string)
  default     = ["*"]
}

variable "tags" {
  description = "Tags adicionales para aplicar a todos los recursos"
  type        = map(string)
  default     = {}
}
