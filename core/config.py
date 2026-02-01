from pydantic_settings import BaseSettings, SettingsConfigDict


class Setting(BaseSettings):
    APP_NAME: str = "..."
    ENVIRONMENT: str
    DEBUG: bool

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=True
    )


setting = Setting()  # pyright: ignore[reportCallIssue]
