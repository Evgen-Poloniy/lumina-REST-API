import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings

class LoggerConfig(BaseModel):
    level: str = 'info'

class ServerConfig(BaseModel):
    reload: bool = False
    timeout_graceful_shutdown: int = 30
    timeout_keep_alive: int = 60
    workers: int = 1

class LLMConfig(BaseModel):
    device: int = 0
    model: str

class StorageConfig(BaseModel):
    context: str

class APIConfig(BaseSettings):
    api_key: str = Field(..., min_length=1)
    api_host: str = Field(..., min_length=1)
    api_port: int = Field(..., ge=1, le=65535)

class Config(BaseSettings):
    logger_config: LoggerConfig = Field(alias="logger")
    server_config: ServerConfig = Field(alias="server")
    llm_config: LLMConfig = Field(alias="llm")
    storage_config: StorageConfig = Field(alias="storage")
    api_key: str
    api_host: str
    api_port: int

    @classmethod
    def load(cls, config_path: str):
        api_config = APIConfig()

        with open(config_path, 'r') as f:
            data = yaml.safe_load(f)

        config = cls(
            api_key=api_config.api_key,
            api_host=api_config.api_host,
            api_port=api_config.api_port,
            **data
        )

        return config
