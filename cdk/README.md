# CDK Python Constructs - CloudFront API Website

Este directorio contiene constructs de AWS CDK en Python equivalentes a los módulos de Terraform del repositorio.

## 📋 Descripción

El construct `CloudFrontApiWebsite` replica la funcionalidad del módulo Terraform `modules/cloudfront-api-website`, creando una arquitectura completa que incluye:

- **Lambda Function**: Función backend para la API
- **API Gateway HTTP (v2)**: Expone la Lambda como API REST
- **S3 Bucket**: Almacena los archivos del website estático
- **CloudFront Distribution**: CDN con dos orígenes (S3 y API Gateway)

## 🏗️ Arquitectura

```
                    ┌─────────────────────────────────────┐
                    │         CloudFront CDN              │
                    │    ┌─────────────────────────┐      │
     Usuario ────►  │    │  Default: S3 Website   │      │
                    │    │  /api/*: API Gateway   │      │
                    │    └─────────────────────────┘      │
                    └──────────┬───────────┬──────────────┘
                               │           │
                    ┌──────────▼───┐   ┌───▼──────────┐
                    │  S3 Bucket   │   │ API Gateway  │
                    │  (Website)   │   │   HTTP v2    │
                    └──────────────┘   └──────┬───────┘
                                              │
                                       ┌──────▼───────┐
                                       │   Lambda     │
                                       │  Function    │
                                       └──────────────┘
```

## 📦 Estructura del Proyecto

```
cdk/
├── app.py                          # Aplicación CDK principal
├── cdk.json                        # Configuración CDK
├── requirements.txt                # Dependencias Python
├── README.md                       # Esta documentación
└── cdk_constructs/
    ├── __init__.py
    └── cloudfront_api_website.py   # Construct principal
```

## 🚀 Inicio Rápido

### Prerrequisitos

- Python 3.8+
- AWS CDK CLI v2
- AWS CLI configurado con credenciales

### Instalación

```bash
# Navegar al directorio CDK
cd cdk

# Crear entorno virtual (recomendado)
python3 -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### Despliegue

```bash
# Ver el template CloudFormation generado
cdk synth

# Ver cambios antes de desplegar
cdk diff

# Desplegar el stack
cdk deploy

# Desplegar con parámetros personalizados
cdk deploy --context project_name=mi-proyecto --context environment=prod
```

### Destruir recursos

```bash
cdk destroy
```

## 📖 Uso del Construct

### Uso Básico

```python
from aws_cdk import Stack, aws_lambda as lambda_
from cdk_constructs import CloudFrontApiWebsite, CloudFrontApiWebsiteProps

class MyStack(Stack):
    def __init__(self, scope, id, **kwargs):
        super().__init__(scope, id, **kwargs)
        
        website = CloudFrontApiWebsite(
            self, "Website",
            props=CloudFrontApiWebsiteProps(
                project_name="mi-app",
                environment="dev",
                lambda_code=lambda_.Code.from_asset("./mi-lambda"),
            )
        )
```

### Uso Avanzado

```python
from aws_cdk import Stack, aws_lambda as lambda_, aws_cloudfront as cloudfront
from aws_cdk import aws_apigatewayv2 as apigwv2
from cdk_constructs import CloudFrontApiWebsite, CloudFrontApiWebsiteProps

class MyStack(Stack):
    def __init__(self, scope, id, **kwargs):
        super().__init__(scope, id, **kwargs)
        
        website = CloudFrontApiWebsite(
            self, "Website",
            props=CloudFrontApiWebsiteProps(
                project_name="mi-app-avanzada",
                environment="prod",
                lambda_code=lambda_.Code.from_asset("./lambda"),
                lambda_handler="app.main",
                lambda_runtime=lambda_.Runtime.PYTHON_3_11,
                lambda_memory_size=256,
                lambda_timeout=60,
                lambda_environment_variables={
                    "DATABASE_URL": "postgres://...",
                    "API_KEY": "xxx",
                },
                cloudfront_price_class=cloudfront.PriceClass.PRICE_CLASS_ALL,
                api_cors_allow_origins=["https://midominio.com"],
                api_cors_allow_methods=[
                    apigwv2.CorsHttpMethod.GET,
                    apigwv2.CorsHttpMethod.POST,
                    apigwv2.CorsHttpMethod.PUT,
                    apigwv2.CorsHttpMethod.DELETE,
                ],
                tags={
                    "Team": "Backend",
                    "CostCenter": "123",
                },
            )
        )
        
        # Acceder a recursos individuales
        bucket = website.website_bucket
        lambda_fn = website.lambda_function
        api = website.http_api
        cdn = website.distribution
```

## ⚙️ Propiedades de Configuración

| Propiedad | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| `project_name` | str | *requerido* | Nombre del proyecto |
| `environment` | str | *requerido* | Ambiente (dev, staging, prod) |
| `lambda_code` | lambda_.Code | *requerido* | Código de la función Lambda |
| `lambda_handler` | str | `index.handler` | Handler de Lambda |
| `lambda_runtime` | lambda_.Runtime | `NODEJS_20_X` | Runtime de Lambda |
| `lambda_memory_size` | int | `128` | Memoria en MB |
| `lambda_timeout` | int | `30` | Timeout en segundos |
| `lambda_environment_variables` | dict | `{}` | Variables de entorno |
| `cloudfront_price_class` | cloudfront.PriceClass | `PRICE_CLASS_100` | Clase de precio CDN |
| `api_cors_allow_origins` | list | `["*"]` | Orígenes CORS permitidos |
| `api_cors_allow_methods` | list | `[GET, POST, OPTIONS]` | Métodos CORS permitidos |
| `api_cors_allow_headers` | list | `["*"]` | Headers CORS permitidos |
| `tags` | dict | `{}` | Tags adicionales |

## 📤 Outputs

El construct expone los siguientes outputs de CloudFormation:

| Output | Descripción |
|--------|-------------|
| `CloudFrontUrl` | URL completa del website |
| `CloudFrontDistributionId` | ID de la distribución |
| `CloudFrontDomainName` | Domain name de CloudFront |
| `ApiGatewayUrl` | URL del API Gateway |
| `ApiGatewayId` | ID del API Gateway |
| `S3BucketName` | Nombre del bucket S3 |
| `S3BucketArn` | ARN del bucket S3 |
| `S3BucketRegionalDomainName` | Domain name regional del S3 |
| `LambdaFunctionName` | Nombre de la función Lambda |
| `LambdaFunctionArn` | ARN de la función Lambda |
| `LambdaRoleArn` | ARN del rol IAM de Lambda |

## 🔄 Equivalencia con Terraform

| Recurso Terraform | Construct CDK |
|-------------------|---------------|
| `aws_lambda_function` | `aws_lambda.Function` (L2) |
| `aws_iam_role` | `aws_iam.Role` (L2) |
| `aws_apigatewayv2_api` | `aws_apigatewayv2.HttpApi` (L2) |
| `aws_apigatewayv2_integration` | `HttpLambdaIntegration` (L2) |
| `aws_apigatewayv2_route` | `HttpApi.add_routes()` (L2) |
| `aws_s3_bucket` | `aws_s3.Bucket` (L2) |
| `aws_cloudfront_distribution` | `aws_cloudfront.Distribution` (L2) |
| `aws_cloudfront_origin_access_control` | Automático con `S3BucketOrigin.with_origin_access_control()` |

## 🧪 Testing

```bash
# Ejecutar tests unitarios (si los hay)
pytest tests/

# Validar el template generado
cdk synth --strict
```

## 📝 Notas

- Todos los recursos usan **constructs L2** para mejor abstracción y defaults seguros
- El bucket S3 tiene `RemovalPolicy.DESTROY` para facilitar cleanup en desarrollo
- CloudFront usa Origin Access Control (OAC) en lugar del deprecado Origin Access Identity (OAI)
- Los tags `Project`, `Environment` y `ManagedBy` se aplican automáticamente

## 🔗 Referencias

- [AWS CDK Python Reference](https://docs.aws.amazon.com/cdk/api/v2/python/)
- [CDK Patterns](https://cdkpatterns.com/)
- [Terraform Module Original](../modules/cloudfront-api-website/)
