"""Application configuration."""

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    APP_NAME: str = "Template API"

    # AWS Configuration
    AWS_REGION: str = "us-west-2"

    # DynamoDB - empty string means use default AWS endpoint
    DYNAMODB_ENDPOINT: str | None = None
    DYNAMODB_TABLE_NAME: str = "items"

    # S3 - empty string means use default AWS endpoint
    S3_ENDPOINT: str | None = None
    S3_BUCKET_NAME: str = "artifacts"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @model_validator(mode="after")
    def convert_empty_to_none(self):
        """Convert empty strings to None for boto3 compatibility."""
        if self.DYNAMODB_ENDPOINT == "":
            self.DYNAMODB_ENDPOINT = None
        if self.S3_ENDPOINT == "":
            self.S3_ENDPOINT = None
        return self


# Create settings instance
settings = Settings()


def get_dynamodb_resource():
    """Get DynamoDB resource with appropriate endpoint."""
    import boto3

    kwargs = {"region_name": settings.AWS_REGION}
    if settings.DYNAMODB_ENDPOINT:
        kwargs["endpoint_url"] = settings.DYNAMODB_ENDPOINT

    return boto3.resource("dynamodb", **kwargs)


def get_s3_client():
    """Get S3 client with appropriate endpoint."""
    import boto3

    kwargs = {"region_name": settings.AWS_REGION}
    if settings.S3_ENDPOINT:
        kwargs["endpoint_url"] = settings.S3_ENDPOINT

    return boto3.client("s3", **kwargs)
