import os
import sys
from loguru import logger
from fastapi import FastAPI
from torchgen import context

from internal.adapter.model.fabric import get_model
from internal.adapter.repository.fabric import get_repository
from internal.service.service import Service
from internal.handler.handler import Handler
from internal.server.http.server import Server
from internal.config.config import Config
from internal.config.constant import CONFIG_PATH, HOST, PORT

if __name__ == "__main__":
    config_path = os.getenv(CONFIG_PATH)
    if config_path is None:
        logger.error(f'Missing value of environmental variable "{CONFIG_PATH}"')
        sys.exit(1)

    host = os.getenv(HOST)
    if host is None:
        logger.error(f'Missing value of environmental variable "{HOST}"')
        sys.exit(1)

    port = os.getenv(PORT)
    if port is None:
        logger.error(f'Missing value of environmental variable "{PORT}"')
        sys.exit(1)

    conf = Config.load(config_path)
    conf.server_conf.host = host
    conf.server_conf.port = int(port)

    model = get_model(conf=conf)
    repos = get_repository(conf=conf)
    service = Service(model=model, repository=repos, conf=conf)
    app = FastAPI(title="LLM Question Answering API")
    handler = Handler(app=app, service=service, conf=conf)
    server = Server(handler=handler, conf=conf)

    try:
        server.run()
    except Exception as e:
        logger.error(f"Server error: {e}")
