# Website con CloudFront, API Gateway y Lambda

Proyecto de Terraform modular para desplegar un website estático con CloudFront, API Gateway y una función Lambda de "Hola Mundo".

## Arquitectura

- **CloudFront**: Distribución CDN que sirve el contenido estático y enruta las peticiones API
- **S3**: Bucket para almacenar los archivos estáticos del website
- **API Gateway HTTP**: API Gateway para exponer la función Lambda
- **Lambda**: Función Node.js que responde con "Hola Mundo"

## Requisitos

- Terraform >= 1.0
- AWS CLI configurado con credenciales
- Node.js (para empaquetar la Lambda)

## Estructura del Proyecto

```
.
├── main.tf                                    # Uso del módulo
├── variables.tf                               # Variables del proyecto
├── outputs.tf                                 # Outputs del proyecto
├── modules/
│   └── cloudfront-api-website/               # Módulo reutilizable
│       ├── main.tf                           # Recursos del módulo
│       ├── variables.tf                      # Variables del módulo
│       ├── outputs.tf                        # Outputs del módulo
│       └── README.md                         # Documentación del módulo
├── lambda/
│   └── index.js                              # Código de la función Lambda
└── website/
    ├── index.html                            # Página principal
    └── error.html                            # Página de error 404
```

## Despliegue

### 1. Empaquetar la función Lambda

```bash
cd lambda
zip -r ../lambda.zip index.js
cd ..
```

### 2. Inicializar Terraform

```bash
terraform init
```

### 3. Revisar el plan

```bash
terraform plan
```

### 4. Aplicar la infraestructura

```bash
terraform apply
```

### 5. Subir los archivos del website a S3

```bash
aws s3 sync website/ s3://$(terraform output -raw s3_bucket_name)/
```

## Acceso

Después del despliegue, Terraform mostrará:

- **cloudfront_url**: URL de CloudFront para acceder al website
- **api_gateway_url**: URL directa del API Gateway
- **s3_bucket_name**: Nombre del bucket S3
- **lambda_function_name**: Nombre de la función Lambda

## Probar la API

```bash
# Obtener la URL de CloudFront
CLOUDFRONT_URL=$(terraform output -raw cloudfront_url)

# Llamar a la API a través de CloudFront
curl $CLOUDFRONT_URL/api/dev/hello
```

## Uso del Módulo

El proyecto utiliza un módulo reutilizable ubicado en `modules/cloudfront-api-website/`. Puedes personalizar el despliegue de varias formas:

### Opción 1: Modificar variables en `main.tf`

```hcl
module "website" {
  source = "./modules/cloudfront-api-website"

  project_name = "mi-proyecto"
  environment  = "prod"
  
  lambda_memory_size = 256
  lambda_timeout     = 60
  
  lambda_environment_variables = {
    API_KEY   = "mi-api-key"
    LOG_LEVEL = "debug"
  }
  
  cloudfront_price_class = "PriceClass_All"
  
  api_cors_allow_origins = [
    "https://midominio.com"
  ]
}
```

### Opción 2: Usar archivo `terraform.tfvars`

```hcl
aws_region   = "us-east-1"
project_name = "mi-proyecto"
environment  = "prod"
```

## Usar el Módulo en Otros Proyectos

Puedes importar este módulo en otros proyectos de Terraform:

```hcl
module "mi_website" {
  source = "git::https://github.com/tu-usuario/tu-repo.git//modules/cloudfront-api-website?ref=v1.0.0"
  
  project_name = "otro-proyecto"
  environment  = "staging"
  
  lambda_zip_path = "${path.root}/dist/lambda.zip"
}
```

O usando una ruta local:

```hcl
module "mi_website" {
  source = "../terraform-modules/cloudfront-api-website"
  
  project_name = "otro-proyecto"
  environment  = "staging"
}
```

## Limpieza

Para eliminar todos los recursos:

```bash
# Vaciar el bucket S3 primero
aws s3 rm s3://$(terraform output -raw s3_bucket_name)/ --recursive

# Destruir la infraestructura
terraform destroy
```

## Notas

- CloudFront puede tardar 15-20 minutos en desplegarse completamente
- El bucket S3 está configurado con acceso privado, solo CloudFront puede acceder
- La API está configurada con CORS para permitir llamadas desde el navegador
- El path `/api/*` en CloudFront se enruta al API Gateway
