from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "UAE Doc Intel Agent"
    environment: str = "local"


settings = Settings()

