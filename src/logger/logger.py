import sys
from loguru import logger
from src.core.config import LoggerConfig


# Setup logger with required format and level
def setup_logger(config: LoggerConfig):
    logger.remove()

    if config.level.lower() == "trace":
        level = "TRACE"
    elif config.level.lower() == "debug":
        level = "DEBUG"
    elif config.level.lower() == "info":
        level = "INFO"
    elif config.level.lower() == "success":
        level = "SUCCESS"
    elif config.level.lower() == "warning":
        level = "WARNING"
    elif config.level.lower() == "error":
        level = "ERROR"
    elif config.level.lower() == "critical":
        level = "CRITICAL"
    else:
        level = "INFO"

    if config.format == "text":
        logger.add(
            sys.stdout,
            level=level
        )
    else:
        logger.add(
            sys.stdout,
            level=level,
            serialize=True
        )
