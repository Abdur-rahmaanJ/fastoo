import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class DefaultSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "Awesome API"
    admin_email: str = "admin@domain.com"
    items_per_user: int = 50

class DevelopmentSettings(DefaultSettings):
    pass

class ProductionSettings(DefaultSettings):
    pass

class TestingSettings(DefaultSettings):
    pass


profiles = {
    "development": DevelopmentSettings,
    "production": ProductionSettings,
    "testing": TestingSettings
}


def get_profile():
    """Profile picked by FASTOO_ENV, defaults to development."""
    return os.environ.get("FASTOO_ENV", "development")
