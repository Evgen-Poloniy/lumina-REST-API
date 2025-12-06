import uvicorn
from loguru import logger
from internal.handler.handler import Handler
from internal.config.config import Config

# Http server
class Server:
    def __init__(self, conf: Config, handler: Handler):
        self.host = conf.server_conf.host
        self.port = conf.server_conf.port
        self.log_level = conf.server_conf.log_level
        self.reload = conf.server_conf.reload
        self.timeout_graceful_shutdown= conf.server_conf.timeout_graceful_shutdown
        self.app = handler.app
        self.handler = handler
        self.handler.init_routes()
        self.db_is_on = conf.database_conf.db_is_on
            
    # Launch http server
    def run(self):
        logger.info(f"server is starting on {self.host}:{self.port}")

        uvicorn.run(
            self.app, 
            host=self.host, 
            port=self.port, 
            reload=self.reload, 
            log_level=self.log_level, 
            timeout_graceful_shutdown=self.timeout_graceful_shutdown,
        )

        if self.db_is_on:
            self.handler.service.repository.close
            logger.info("database connection has closed")
