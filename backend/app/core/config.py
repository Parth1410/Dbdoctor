from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000

    monitored_db_host: str = "127.0.0.1"
    monitored_db_port: int = 5432
    monitored_db_name: str = "app_database"
    monitored_db_user: str = "postgres"
    monitored_db_password: str = ""

    metadata_db_host: str = "127.0.0.1"
    metadata_db_port: int = 5432
    metadata_db_name: str = "dbdoctor_meta"
    metadata_db_user: str = "postgres"
    metadata_db_password: str = ""

    log_level: str = "INFO"


settings = Settings()