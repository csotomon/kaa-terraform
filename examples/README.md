# Ejemplos de Uso del Módulo

Esta carpeta contiene ejemplos de cómo usar el módulo `cloudfront-api-website`.

## Ejemplos Disponibles

### Basic

Ejemplo básico con configuración mínima.

```bash
cd examples/basic
terraform init
terraform apply
```

### Advanced

Ejemplo avanzado con múltiples ambientes (dev y prod) y configuración completa.

```bash
cd examples/advanced
terraform init
terraform apply
```

## Estructura de Ejemplos

Cada ejemplo incluye:
- `main.tf` - Configuración de Terraform usando el módulo
- Outputs relevantes para el caso de uso

## Notas

- Asegúrate de tener el archivo `lambda.zip` en la carpeta del ejemplo antes de ejecutar
- Los ejemplos asumen que tienes AWS CLI configurado con credenciales válidas
- Recuerda ejecutar `terraform destroy` después de probar para evitar costos
