import yaml
from typing import Optional
from pathlib import Path
from pydantic import BaseModel

class ServerConfig(BaseModel):
    host: str = None
    port: int = None
    log_level: str = "info"
    reload: bool = False
    timeout_graceful_shutdown: int = 5

class ModelConfig(BaseModel):
    device: int = None
    model_name: str = None
    model_type: str = "generative"
    context_name: Optional[str] = None
    context_path: Optional[str] = None

class DatabaseConfig(BaseModel):
    db_name: Optional[str] = None
    db_path: Optional[str] = None
    db_is_on: bool = True

class Config(BaseModel):
    server_conf: ServerConfig = ServerConfig()
    model_conf: ModelConfig = ModelConfig()
    database_conf: DatabaseConfig = DatabaseConfig()

    @classmethod
    def load(cls, path: str | Path):
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return cls(
            server_conf=ServerConfig(**data.get("server", {})),
            model_conf=ModelConfig(**data.get("model", {})),
            database_conf=DatabaseConfig(**data.get("database", {})),
        )
