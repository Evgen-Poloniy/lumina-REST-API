from loguru import logger
import sys

from internal.config.config import ModelConfig
from internal.dto.error import Error
from pkg.storage.context_storage.context_storage import ContextStorage

# Class for local storage context for LLM
class ContextLocalstorage(ContextStorage):
    def __init__(self, conf: ModelConfig):
        logger.info("Loading localstorage context")
        self.context_path = conf.context_path

        if self.context_path is None:
            logger.error("Context path to contextual LLM is required")
            sys.exit(1)


    def get_context(self) -> tuple[str, Error]:
        with open(self.context_path, "r", encoding="utf-8") as file:
            return file.read(), None
