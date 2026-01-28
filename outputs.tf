output "cloudfront_url" {
  description = "URL de CloudFront"
  value       = module.website.cloudfront_url
}

output "api_gateway_url" {
  description = "URL del API Gateway"
  value       = module.website.api_gateway_url
}

output "s3_bucket_name" {
  description = "Nombre del bucket S3"
  value       = module.website.s3_bucket_name
}

output "lambda_function_name" {
  description = "Nombre de la función Lambda"
  value       = module.website.lambda_function_name
}

output "cloudfront_distribution_id" {
  description = "ID de la distribución CloudFront"
  value       = module.website.cloudfront_distribution_id
}
