from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://suruser:surpass@localhost:5432/sur_shabda_taal"
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    cors_origins: str = "http://localhost:3000"
    upload_dir: str = "./uploads"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
