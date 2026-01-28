"""
CloudFront API Website CDK Construct

Este construct crea una arquitectura completa de website estático con API backend:
- Lambda Function para el backend API
- API Gateway HTTP (v2) para exponer la Lambda
- S3 Bucket para hosting del website estático
- CloudFront Distribution con orígenes S3 y API Gateway

Equivalente al módulo Terraform: modules/cloudfront-api-website
"""

from dataclasses import dataclass, field
from typing import Optional

from aws_cdk import (
    Aws,
    CfnOutput,
    Duration,
    RemovalPolicy,
    Tags,
)
from aws_cdk import aws_apigatewayv2 as apigwv2
from aws_cdk import aws_apigatewayv2_integrations as apigwv2_integrations
from aws_cdk import aws_cloudfront as cloudfront
from aws_cdk import aws_cloudfront_origins as origins
from aws_cdk import aws_iam as iam
from aws_cdk import aws_lambda as lambda_
from aws_cdk import aws_s3 as s3
from constructs import Construct


@dataclass
class CloudFrontApiWebsiteProps:
    """Propiedades de configuración para el construct CloudFrontApiWebsite.
    
    Attributes:
        project_name: Nombre del proyecto (usado para nombrar recursos).
        environment: Ambiente de despliegue (dev, staging, prod).
        lambda_code: Código de la función Lambda (aws_lambda.Code).
        lambda_handler: Handler de la función Lambda.
        lambda_runtime: Runtime de la función Lambda.
        lambda_memory_size: Memoria asignada a la función Lambda (MB).
        lambda_timeout: Timeout de la función Lambda (segundos).
        lambda_environment_variables: Variables de entorno para Lambda.
        cloudfront_price_class: Clase de precio de CloudFront.
        api_cors_allow_origins: Orígenes permitidos para CORS.
        api_cors_allow_methods: Métodos HTTP permitidos para CORS.
        api_cors_allow_headers: Headers permitidos para CORS.
        tags: Tags adicionales para aplicar a todos los recursos.
    """
    project_name: str
    environment: str
    lambda_code: lambda_.Code
    lambda_handler: str = "index.handler"
    lambda_runtime: lambda_.Runtime = lambda_.Runtime.NODEJS_20_X
    lambda_memory_size: int = 128
    lambda_timeout: int = 30
    lambda_environment_variables: dict = field(default_factory=dict)
    cloudfront_price_class: cloudfront.PriceClass = cloudfront.PriceClass.PRICE_CLASS_100
    api_cors_allow_origins: list = field(default_factory=lambda: ["*"])
    api_cors_allow_methods: list = field(default_factory=lambda: [
        apigwv2.CorsHttpMethod.GET,
        apigwv2.CorsHttpMethod.POST,
        apigwv2.CorsHttpMethod.OPTIONS
    ])
    api_cors_allow_headers: list = field(default_factory=lambda: ["*"])
    tags: dict = field(default_factory=dict)


class CloudFrontApiWebsite(Construct):
    """CDK Construct que crea una arquitectura CloudFront + API Gateway + S3.
    
    Este construct replica la funcionalidad del módulo Terraform
    'cloudfront-api-website' utilizando constructs L2 de CDK donde sea posible.
    
    Recursos creados:
    - Lambda Function con IAM Role
    - API Gateway HTTP con integración Lambda
    - S3 Bucket para website estático
    - CloudFront Distribution con OAC
    
    Example:
        ```python
        from aws_cdk import aws_lambda as lambda_
        from cdk_constructs import CloudFrontApiWebsite, CloudFrontApiWebsiteProps
        
        website = CloudFrontApiWebsite(
            self, "MyWebsite",
            props=CloudFrontApiWebsiteProps(
                project_name="my-app",
                environment="dev",
                lambda_code=lambda_.Code.from_asset("./lambda"),
            )
        )
        ```
    """

    def __init__(
        self,
        scope: Construct,
        id: str,
        props: CloudFrontApiWebsiteProps,
    ) -> None:
        """Inicializa el construct CloudFrontApiWebsite.
        
        Args:
            scope: El scope padre del construct.
            id: Identificador único del construct.
            props: Propiedades de configuración.
        """
        super().__init__(scope, id)
        
        self._props = props
        self._common_tags = {
            "Project": props.project_name,
            "Environment": props.environment,
            "ManagedBy": "CDK",
            **props.tags
        }
        
        # Crear recursos
        self._create_lambda_function()
        self._create_api_gateway()
        self._create_s3_bucket()
        self._create_cloudfront_distribution()
        self._create_outputs()
        self._apply_tags()

    def _create_lambda_function(self) -> None:
        """Crea la función Lambda con su rol IAM usando L2 constructs."""
        # IAM Role para Lambda (L2)
        self._lambda_role = iam.Role(
            self, "LambdaRole",
            role_name=f"{self._props.project_name}-lambda-role-{self._props.environment}",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name(
                    "service-role/AWSLambdaBasicExecutionRole"
                )
            ],
        )
        
        # Lambda Function (L2)
        environment_vars = {
            "ENVIRONMENT": self._props.environment,
            "PROJECT": self._props.project_name,
            **self._props.lambda_environment_variables
        }
        
        self._lambda_function = lambda_.Function(
            self, "HelloWorldFunction",
            function_name=f"{self._props.project_name}-hello-world-{self._props.environment}",
            runtime=self._props.lambda_runtime,
            handler=self._props.lambda_handler,
            code=self._props.lambda_code,
            role=self._lambda_role,
            memory_size=self._props.lambda_memory_size,
            timeout=Duration.seconds(self._props.lambda_timeout),
            environment=environment_vars,
        )

    def _create_api_gateway(self) -> None:
        """Crea el API Gateway HTTP con integración Lambda usando L2 constructs."""
        # API Gateway HTTP (L2)
        self._http_api = apigwv2.HttpApi(
            self, "HttpApi",
            api_name=f"{self._props.project_name}-api-{self._props.environment}",
            cors_preflight=apigwv2.CorsPreflightOptions(
                allow_origins=self._props.api_cors_allow_origins,
                allow_methods=self._props.api_cors_allow_methods,
                allow_headers=self._props.api_cors_allow_headers,
            ),
        )
        
        # Lambda Integration (L2)
        lambda_integration = apigwv2_integrations.HttpLambdaIntegration(
            "LambdaIntegration",
            self._lambda_function,
        )
        
        # Route GET /hello (L2)
        self._http_api.add_routes(
            path="/hello",
            methods=[apigwv2.HttpMethod.GET],
            integration=lambda_integration,
        )

    def _create_s3_bucket(self) -> None:
        """Crea el bucket S3 para el website estático usando L2 constructs."""
        # S3 Bucket (L2)
        self._website_bucket = s3.Bucket(
            self, "WebsiteBucket",
            bucket_name=f"{self._props.project_name}-website-{self._props.environment}-{Aws.ACCOUNT_ID}",
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True,
            website_index_document="index.html",
            website_error_document="error.html",
        )

    def _create_cloudfront_distribution(self) -> None:
        """Crea la distribución CloudFront usando L2 constructs."""
        # Origin Access Control para S3 está manejado automáticamente
        # por S3BucketOrigin.withOriginAccessControl() en L2
        
        # S3 Origin con OAC (L2)
        s3_origin = origins.S3BucketOrigin.with_origin_access_control(
            self._website_bucket,
        )
        
        # API Gateway Origin (L2)
        # Necesitamos extraer el dominio del endpoint del API Gateway
        api_origin = origins.HttpOrigin(
            f"{self._http_api.http_api_id}.execute-api.{Aws.REGION}.amazonaws.com",
            origin_path=f"/{self._props.environment}",
            protocol_policy=cloudfront.OriginProtocolPolicy.HTTPS_ONLY,
        )
        
        # CloudFront Distribution (L2)
        self._distribution = cloudfront.Distribution(
            self, "Distribution",
            enabled=True,
            default_root_object="index.html",
            price_class=self._props.cloudfront_price_class,
            default_behavior=cloudfront.BehaviorOptions(
                origin=s3_origin,
                allowed_methods=cloudfront.AllowedMethods.ALLOW_GET_HEAD_OPTIONS,
                cached_methods=cloudfront.CachedMethods.CACHE_GET_HEAD,
                viewer_protocol_policy=cloudfront.ViewerProtocolPolicy.REDIRECT_TO_HTTPS,
                cache_policy=cloudfront.CachePolicy.CACHING_OPTIMIZED,
            ),
            additional_behaviors={
                "/api/*": cloudfront.BehaviorOptions(
                    origin=api_origin,
                    allowed_methods=cloudfront.AllowedMethods.ALLOW_ALL,
                    cached_methods=cloudfront.CachedMethods.CACHE_GET_HEAD,
                    viewer_protocol_policy=cloudfront.ViewerProtocolPolicy.HTTPS_ONLY,
                    cache_policy=cloudfront.CachePolicy.CACHING_DISABLED,
                    origin_request_policy=cloudfront.OriginRequestPolicy.ALL_VIEWER_EXCEPT_HOST_HEADER,
                ),
            },
        )

    def _create_outputs(self) -> None:
        """Crea los outputs de CloudFormation."""
        CfnOutput(
            self, "CloudFrontUrl",
            value=f"https://{self._distribution.distribution_domain_name}",
            description="URL de CloudFront para acceder al website",
        )
        
        CfnOutput(
            self, "CloudFrontDistributionId",
            value=self._distribution.distribution_id,
            description="ID de la distribución CloudFront",
        )
        
        CfnOutput(
            self, "CloudFrontDomainName",
            value=self._distribution.distribution_domain_name,
            description="Domain name de CloudFront",
        )
        
        CfnOutput(
            self, "ApiGatewayUrl",
            value=self._http_api.api_endpoint,
            description="URL del API Gateway",
        )
        
        CfnOutput(
            self, "ApiGatewayId",
            value=self._http_api.http_api_id,
            description="ID del API Gateway",
        )
        
        CfnOutput(
            self, "S3BucketName",
            value=self._website_bucket.bucket_name,
            description="Nombre del bucket S3",
        )
        
        CfnOutput(
            self, "S3BucketArn",
            value=self._website_bucket.bucket_arn,
            description="ARN del bucket S3",
        )
        
        CfnOutput(
            self, "S3BucketRegionalDomainName",
            value=self._website_bucket.bucket_regional_domain_name,
            description="Domain name regional del bucket S3",
        )
        
        CfnOutput(
            self, "LambdaFunctionName",
            value=self._lambda_function.function_name,
            description="Nombre de la función Lambda",
        )
        
        CfnOutput(
            self, "LambdaFunctionArn",
            value=self._lambda_function.function_arn,
            description="ARN de la función Lambda",
        )
        
        CfnOutput(
            self, "LambdaRoleArn",
            value=self._lambda_role.role_arn,
            description="ARN del rol IAM de Lambda",
        )

    def _apply_tags(self) -> None:
        """Aplica tags comunes a todos los recursos."""
        for key, value in self._common_tags.items():
            Tags.of(self).add(key, value)

    # Propiedades públicas para acceso a los recursos creados
    @property
    def lambda_function(self) -> lambda_.Function:
        """Retorna la función Lambda creada."""
        return self._lambda_function

    @property
    def lambda_role(self) -> iam.Role:
        """Retorna el rol IAM de Lambda."""
        return self._lambda_role

    @property
    def http_api(self) -> apigwv2.HttpApi:
        """Retorna el API Gateway HTTP."""
        return self._http_api

    @property
    def website_bucket(self) -> s3.Bucket:
        """Retorna el bucket S3 del website."""
        return self._website_bucket

    @property
    def distribution(self) -> cloudfront.Distribution:
        """Retorna la distribución CloudFront."""
        return self._distribution
