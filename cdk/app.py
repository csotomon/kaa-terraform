#!/usr/bin/env python3
"""
CDK Application - CloudFront API Website

Esta aplicación CDK crea una arquitectura completa equivalente al módulo
Terraform 'cloudfront-api-website'. Incluye:
- Lambda Function para backend API
- API Gateway HTTP (v2)
- S3 Bucket para website estático
- CloudFront Distribution

Uso:
    cdk synth     # Generar template CloudFormation
    cdk deploy    # Desplegar stack
    cdk diff      # Ver cambios
"""

import os

import aws_cdk as cdk
from aws_cdk import aws_cloudfront as cloudfront
from aws_cdk import aws_lambda as lambda_

from cdk_constructs import CloudFrontApiWebsite, CloudFrontApiWebsiteProps


class CloudFrontApiWebsiteStack(cdk.Stack):
    """Stack CDK que despliega la arquitectura CloudFront API Website."""

    def __init__(
        self,
        scope: cdk.App,
        construct_id: str,
        project_name: str = "my-website",
        environment: str = "dev",
        **kwargs
    ) -> None:
        """Inicializa el stack.
        
        Args:
            scope: App CDK.
            construct_id: ID del stack.
            project_name: Nombre del proyecto.
            environment: Ambiente (dev, staging, prod).
            **kwargs: Argumentos adicionales del stack.
        """
        super().__init__(scope, construct_id, **kwargs)

        # Obtener la ruta al código Lambda
        # Asumimos que el código está en ../lambda relativo a este archivo
        lambda_code_path = os.path.join(os.path.dirname(__file__), "..", "lambda")
        
        # Crear el construct CloudFrontApiWebsite
        self.website = CloudFrontApiWebsite(
            self, "Website",
            props=CloudFrontApiWebsiteProps(
                project_name=project_name,
                environment=environment,
                lambda_code=lambda_.Code.from_asset(lambda_code_path),
                lambda_runtime=lambda_.Runtime.NODEJS_20_X,
                lambda_handler="index.handler",
                lambda_memory_size=128,
                lambda_timeout=30,
                lambda_environment_variables={
                    "LOG_LEVEL": "info",
                },
                cloudfront_price_class=cloudfront.PriceClass.PRICE_CLASS_100,
                api_cors_allow_origins=["*"],
                tags={
                    "Owner": "DevOps Team",
                    "Cost": "Development",
                },
            )
        )


def main():
    """Punto de entrada de la aplicación CDK."""
    app = cdk.App()

    # Obtener configuración desde context o usar defaults
    project_name = app.node.try_get_context("project_name") or "my-website"
    environment = app.node.try_get_context("environment") or "dev"
    
    # Crear el stack
    CloudFrontApiWebsiteStack(
        app, f"{project_name}-{environment}",
        project_name=project_name,
        environment=environment,
        env=cdk.Environment(
            account=os.environ.get("CDK_DEFAULT_ACCOUNT"),
            region=os.environ.get("CDK_DEFAULT_REGION", "us-east-1"),
        ),
        description=f"CloudFront API Website Stack - {project_name} ({environment})",
    )

    app.synth()


if __name__ == "__main__":
    main()
